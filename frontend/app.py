import streamlit as st
import requests

st.set_page_config(page_title="Career Advisor Chatbot", layout="centered")
st.title("🎓 Career Advisor Chatbot")

with open("style.css") as f:
    st.markdown(f"<style>{f.read()}</style>", unsafe_allow_html=True)

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

with st.form(key="chat_form", clear_on_submit=True):
    user_input = st.text_input("Type your message here...", key="user_input")
    submit = st.form_submit_button("Send")

if submit and user_input:
    st.session_state.chat_history.append(("user", user_input))

    try:
        response = requests.post("http://localhost:8000/chat", json={"message": user_input})
        bot_reply = response.json().get("response", "")
    except Exception as e:
        bot_reply = f"⚠️ Error contacting backend: {e}"

    st.session_state.chat_history.append(("bot", bot_reply))

st.markdown('<div class="chat-container">', unsafe_allow_html=True)

for sender, message in st.session_state.chat_history:
    bubble_class = "user-bubble" if sender == "user" else "bot-bubble"
    st.markdown(
        f'<div class="chat-message"><div class="chat-bubble {bubble_class}">{message}</div></div>',
        unsafe_allow_html=True
    )

st.markdown('</div>', unsafe_allow_html=True)
