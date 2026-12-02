import streamlit as st
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"
MODEL = "llama3.2"

st.set_page_config(
    page_title="My AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.title("🤖 My AI Chatbot")
    st.caption("Powered by Llama 3.2")

    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()

    st.divider()
    st.caption("Your conversations appear here.")

# Main page
st.title("AI Assistant")
st.write("Ask me anything. I'm here to help!")

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Message your AI assistant..."):

    # Display user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI response
    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            try:
                response = requests.post(
                    OLLAMA_URL,
                    json={
                        "model": MODEL,
                        "messages": st.session_state.messages,
                        "stream": False
                    },
                    timeout=120
                )

                response.raise_for_status()

                ai_response = response.json()["message"]["content"]

                st.markdown(ai_response)

                st.session_state.messages.append({
                    "role": "assistant",
                    "content": ai_response
                })

            except requests.exceptions.RequestException as e:
                st.error(f"Unable to connect to Ollama: {e}")
