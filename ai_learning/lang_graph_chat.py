# LangGraph is essentially a state machine — you define nodes (functions), connect them with edges, and data flows through as state. Each node receives the current state, does something, and returns updates that get merged back into the state. 
# The graph handles the flow from node to node automatically.
# This becomes powerful when you add conditional edges (branching based on state), tool calling nodes, 
# and human-in-the-loop checkpoints — which is where LangGraph really shines over just chaining function calls manually like you were doing earlier with the Gemini function calling loop.
from dotenv import load_dotenv
from typing import Annotated
from typing_extensions import TypedDict
import os
from langgraph.graph.message import add_messages
from langgraph.graph import StateGraph, START, END
from langchain.chat_models import init_chat_model
load_dotenv()
llm = init_chat_model(model="gemini-3.5-flash", model_provider="google_genai",api_key=os.environ["GEMINI_API_KEY"])

# we need to maintaina astate in langrapgha and wach node ha its own state
class State(TypedDict):
    messages: Annotated[list, add_messages]


def chatbot_node(state: State) -> State:
    print(f"Chatbot node received state: {state}")
    response = llm.invoke(state.get("messages"))
    print(f"Chatbot node response: {response}")
    # this will appedn in the state the new message
    return {"messages": [response]}

def sample_node(state: State) -> State:
    print(f"Sample node received state: {state}")
    return {"messages": ["This is a sample message"]}

graph_builder = StateGraph(State)
# adding a node to the grapgh
graph_builder.add_node("sample_node", sample_node)
graph_builder.add_node("chatbot_node", chatbot_node)

# connection to each node
graph_builder.add_edge(START, "chatbot_node")
graph_builder.add_edge("chatbot_node", "sample_node")
graph_builder.add_edge("sample_node", END)

graph = graph_builder.compile()

updated_state = graph.invoke({"messages": ["Hi, My name is shaheer ahmed and i am from pakistan?"]})
print("updated state: ", updated_state)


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