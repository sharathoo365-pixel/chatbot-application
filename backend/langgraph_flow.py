from langgraph.graph import StateGraph, END
from typing import TypedDict, Literal, Optional
import google.generativeai as palm
import re

palm.configure(api_key="AIzaSyCTogTAUE5f3fmUR1yjUzLddy31jFZxiQg")  

class GraphState(TypedDict):
    user_input: str
    intent: Optional[Literal["career", "resume", "interview", "chat"]]
    response: Optional[str]


def detect_intent(state: GraphState) -> GraphState:
    message = state["user_input"].lower()
    intent = "chat"  # default fallback

    if re.search(r"(career|job|future|field|choose)", message):
        intent = "career"
    elif re.search(r"(resume|cv|cover letter)", message):
        intent = "resume"
    elif re.search(r"(interview|questions|prepare)", message):
        intent = "interview"
    else:
        intent = "chat"

    state["intent"] = intent
    return state

def handle_career(state: GraphState) -> GraphState:
    question = state["user_input"]
    prompt = f"You are a career advisor. Help the user with career-related advice.\n\nUser: {question}"
    response = palm.chat(messages=[{"role": "user", "content": prompt}])
    state["response"] = response.last
    return state

def handle_resume(state: GraphState) -> GraphState:
    question = state["user_input"]
    prompt = f"You are a professional resume coach. Provide feedback or tips.\n\nUser: {question}"
    response = palm.chat(messages=[{"role": "user", "content": prompt}])
    state["response"] = response.last
    return state

def handle_interview(state: GraphState) -> GraphState:
    question = state["user_input"]
    prompt = f"You are an interview coach. Give practical advice and mock questions.\n\nUser: {question}"
    response = palm.chat(messages=[{"role": "user", "content": prompt}])
    state["response"] = response.last
    return state

def handle_chat(state: GraphState) -> GraphState:
    question = state["user_input"]
    response = palm.chat(messages=[{"role": "user", "content": question}])
    state["response"] = response.last
    return state

def build_career_bot_graph():
    graph = StateGraph(GraphState)

    # Nodes
    graph.add_node("detect_intent", detect_intent)
    graph.add_node("career", handle_career)
    graph.add_node("resume", handle_resume)
    graph.add_node("interview", handle_interview)
    graph.add_node("chat", handle_chat)

    graph.set_entry_point("detect_intent")

    graph.add_conditional_edges(
        "detect_intent",
        lambda state: state["intent"],
        {
            "career": "career",
            "resume": "resume",
            "interview": "interview",
            "chat": "chat",
        },
    )

    graph.add_edge("career", END)
    graph.add_edge("resume", END)
    graph.add_edge("interview", END)
    graph.add_edge("chat", END)

    return graph.compile()
