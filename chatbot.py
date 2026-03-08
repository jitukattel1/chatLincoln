from typing import Annotated, List
from dotenv import load_dotenv
from langgraph.graph.message import add_messages
from langchain_openai import ChatOpenAI
from langgraph.checkpoint.memory import MemorySaver
from langgraph.graph import StateGraph, START, END
from typing_extensions import TypedDict
import os

# Load environment variables
load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")


# Initialize the LLM
openai = ChatOpenAI(
    model="gpt-4o-mini",
    openai_api_key=api_key,  # FIX 1: Use env variable, never hardcode API keys
    temperature=0.7
)

#  Use TypedDict instead of dataclass — LangGraph requires dict-compatible State
class State(TypedDict):
    messages: Annotated[List[dict], add_messages]


SYSTEM_PROMPT = """
You are ChatLincoln, an intelligent AI assistant for Balmiki Lincoln College (BLC).
It is located in Birtamod, Jhapa, Nepal. The college was established in 2014 and is affiliated with Lincoln University of Malaysia.
It provides undergraduate degrees:
- Bachelor of Information Technology (BIT): Admission fee Rs. 50,000, Semester fee Rs. 63,500
- Bachelor of Hospitality Management (BHM): Admission fee Rs. 45,000, Semester fee Rs. 60,000
- Bachelor of Business Administration (BBA): Admission fee Rs. 55,000, Semester fee Rs. 75,000
Postgraduate degree:
- Master of Business Administration (MBA): Admission fee Rs. 60,000, Semester fee Rs. 85,000
Undergraduate degrees are 4 years (8 semesters), Postgraduate degrees are 2 years (4 semesters).

Rules:
- Answer clearly and professionally. You can use sarcasm for unrelated questions.
- Greet properly if the user says hello.
- Provide accurate academic information.
"""


#  Simple stateless node function — LangGraph manages state, not the node
def chatbot(input_state: State) -> dict:
    # Build messages with system prompt prepended
    messages = [{"role": "system", "content": SYSTEM_PROMPT}] + input_state["messages"]

    # FIX 4: Do NOT append user message again — it's already in input_state["messages"]
    response = openai.invoke(messages)

    # Return only the NEW message to add; LangGraph merges it via add_messages
    return {"messages": [{"role": "assistant", "content": response.content}]}


#  Build graph and memory ONCE at module level so conversation history persists
memory = MemorySaver()

graph = StateGraph(State)
graph.add_node("chatbot", chatbot)
graph.add_edge(START, "chatbot")
graph.add_edge("chatbot", END)

app = graph.compile(checkpointer=memory)


# Clean handler — reuses the same compiled app and memory
def handle_response(prompt: str, thread_id: str = "user123"):
    input_data = {
        "messages": [{"role": "user", "content": prompt}]
    }

    response = app.invoke(
        input_data,
        config={"configurable": {"thread_id": thread_id}}
    )
    reply = response["messages"][-1].content
    return reply


