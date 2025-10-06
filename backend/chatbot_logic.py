from langgraph_flow import build_career_bot_graph

graph = build_career_bot_graph()

def get_chat_response(user_input: str) -> str:
    try:
        result = graph.invoke({"user_input": user_input})
        return result["response"]
    except Exception as e:
        return f"Error: {e}"
