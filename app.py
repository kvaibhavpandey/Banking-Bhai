import streamlit as st
from core.db import init_db
from core.chatbot import handle_message

# initialize DB
init_db()

st.set_page_config(page_title="Banking Bhai 2.0", page_icon="💰")

st.title("💰 Banking Bhai 2.0 – Smart Banking Assistant")
st.write("Talk to your local banking assistant. No real money, just a demo for projects and learning.")

if "history" not in st.session_state:
    st.session_state.history = []

user_input = st.text_input("Ask me anything about your money, savings, investments, etc.", key="user_input")

if st.button("Send") and user_input.strip():
    reply = handle_message(user_input, context={})
    st.session_state.history.append(("You", user_input))
    st.session_state.history.append(("Banking Bhai", reply))
    st.session_state.user_input = ""

st.subheader("Conversation")
for speaker, text in st.session_state.history:
    if speaker == "You":
        st.markdown(f"**🧑 {speaker}:** {text}")
    else:
        st.markdown(f"**🤖 {speaker}:** {text}")
