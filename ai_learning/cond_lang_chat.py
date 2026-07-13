# LangGraph is essentially a state machine — you define nodes (functions), connect them with edges, and data flows through as state. Each node receives the current state, does something, and returns updates that get merged back into the state. 
# The graph handles the flow from node to node automatically.
# This becomes powerful when you add conditional edges (branching based on state), tool calling nodes, 
# and human-in-the-loop checkpoints — which is where LangGraph really shines over just chaining function calls manually like you were doing earlier with the Gemini function calling loop.
from dotenv import load_dotenv
from typing import Optional, Annotated
from typing_extensions import TypedDict
import os
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from google import genai

load_dotenv()
client = genai.Client(api_key=os.environ["GEMINI_API_KEY"])

# we need to maintaina astate in langrapgha and wach node ha its own state
class State(TypedDict):
    user_query: str
    llm_output: Optional[str]
    is_good: Optional[bool]
    messages: Annotated[list, add_messages]


# Node 1: Generate a response
def chatbot_node(state: State) -> State:
    print(f"\n--- Chatbot Node ---")
    print(f"Query: {state.get('user_query')}")

    response = client.interactions.create(
        model="gemini-2.5-flash",
        input=state.get("user_query"),
        system_instruction="""You are a helpful chatbot that can answer questions and help with tasks."""
    )
    print(f"Chatbot node response: {response}")
    return {
        "llm_output": response.output_text,
        "messages": [response.output_text]
    }

# Node 2: Evaluate if the response is good
def evaluate_node(state: State):
    print(f"\n--- Evaluate Node ---")
    print(f"Evaluate node received state: {state}")

    response = client.interactions.create(
        model="gemini-2.5-flash",
        input=f"The user's response was: {state.get('llm_output')}. Is it good? Please respond with a boolean value.",
        system_instruction="You are a strict evaluator. Reply with only 'good' or 'bad'."
    )
    evaluation = response.output_text.strip().lower()
    is_good = "good" in evaluation
    return {
        "is_good": is_good,
        "messages": [f"Evaluation: {evaluation}"]
    }
# Conditional function — decides which edge to follow
# This is NOT a node, it's a routing function
def should_continue(state: State) -> bool:
    if  state.get("is_good"):
        return "end"
    else:
        return "retry"

# Node 3: Final output
def end_node(state: State):
    print(f"\n--- End Node ---")
    print(f"Final output: {state.get('llm_output')}")
    return {
        "messages": [f"Final apprcoved answer: {state.get('llm_output')}"],
    }




graph_builder = StateGraph(State)

# Add nodes
graph_builder.add_node("chatbot_node", chatbot_node)
graph_builder.add_node("evaluate_node", evaluate_node)
graph_builder.add_node("end_node", end_node)


# connection to each node
graph_builder.add_edge(START, "chatbot_node")
graph_builder.add_edge("chatbot_node", "evaluate_node")


# Conditional edge — this is the key part!
graph_builder.add_conditional_edges(
    "evaluate_node",          # from this node...
    should_continue,          # run this function to decide...
    {
        "retry": "chatbot_node",  # if "retry" → go back to chatbot
        "end": "end_node"         # if "end" → go to end_node
    }
)
graph_builder.add_edge("end_node", END)

graph = graph_builder.compile()

# Run it — make sure to include user_query
updated_state = graph.invoke({
    "messages": ["Hi, what is Python?"],
    "user_query": "What is Python programming language?"
})

print("\n--- Final State ---")
print(f"Answer: {updated_state.get('llm_output')}")
print(f"Approved: {updated_state.get('is_good')}")


# START
#   ↓
# chatbot_node: receives ["Hi, My name is shaheer..."]
#              → sends to Gemini → gets AI response
#              → state: ["Hi...", <AI response>]
#   ↓
# sample_node: receives the accumulated state
#              → appends "This is a sample message"
#              → state: ["Hi...", <AI response>, "This is a sample message"]
#   ↓
# END