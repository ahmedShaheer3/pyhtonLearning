from dotenv import load_dotenv
load_dotenv()

from typing import Optional, Annotated
from typing_extensions import TypedDict
import os
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from google import genai
from langgraph.checkpoint.mongodb import MongoDBSaver

client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])


class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]
    messages: Annotated[list, add_messages]


def chatbot_node(state: State) -> dict:
    print(f"\n--- Chatbot Node ---")
    print(f"Query: {state.get('user_query')}")

    response = client.interactions.create(
        model="gemini-3.5-flash",
        input=state.get("user_query"),
        system_instruction="You are a helpful chatbot. Give concise answers."
    )
    print(f"Response: {response.output_text}")
    return {
        "llm_output": response.output_text,
        "messages": [response.output_text]
    }


def evaluate_node(state: State) -> dict:
    print(f"\n--- Evaluate Node ---")

    response = client.interactions.create(
        model="gemini-3.5-flash",
        input=f"""Evaluate this response. Is it helpful?

User asked: {state.get('user_query')}
Response: {state.get('llm_output')}

Reply with ONLY "good" or "bad".""",
        system_instruction="You are a strict evaluator. Reply with only 'good' or 'bad'."
    )
    evaluation = response.output_text.strip().lower()
    is_good = "good" in evaluation
    print(f"Evaluation: {evaluation}, Is good: {is_good}")
    return {
        "is_good": is_good,
        "messages": [f"Evaluation: {evaluation}"]
    }


def should_continue(state: State) -> str:
    if state.get("is_good"):
        return "end"
    else:
        return "retry"


def end_node(state: State) -> dict:
    print(f"\n--- End Node ---")
    print(f"Final output: {state.get('llm_output')}")
    return {
        "messages": [f"Final approved answer: {state.get('llm_output')}"]
    }


# Step 1: BUILD the graph first
graph_builder = StateGraph(State)

graph_builder.add_node("chatbot_node", chatbot_node)
graph_builder.add_node("evaluate_node", evaluate_node)
graph_builder.add_node("end_node", end_node)

graph_builder.add_edge(START, "chatbot_node")
graph_builder.add_edge("chatbot_node", "evaluate_node")
graph_builder.add_conditional_edges(
    "evaluate_node",
    should_continue,
    {
        "retry": "chatbot_node",
        "end": "end_node"
    }
)
graph_builder.add_edge("end_node", END)

# Step 2: COMPILE with checkpointer
MONGODB_URI = "mongodb://localhost:27017"

with MongoDBSaver.from_conn_string(MONGODB_URI) as checkpointer:
    graph = graph_builder.compile(checkpointer=checkpointer)

    # Session 1: introduce yourself
    config = {"configurable": {"thread_id": "user_shaheer_session_1"}}

    print("=" * 50)
    print("SESSION 1: Introduction")
    print("=" * 50)

    result1 = graph.invoke({
        "messages": ["Hi, my name is shaheer"],
        "user_query": "Hi, my name is shaheer and I am from Pakistan"
    }, config=config)

    print(f"\nSession 1 answer: {result1.get('llm_output')}")

    # Session 2: ask if it remembers — SAME thread_id!
    print("\n" + "=" * 50)
    print("SESSION 2: Does it remember?")
    print("=" * 50)

    result2 = graph.invoke({
        "messages": ["What is my name?"],
        "user_query": "What is my name?"
    }, config=config)  # same config = same thread = same memory

    print(f"\nSession 2 answer: {result2.get('llm_output')}")