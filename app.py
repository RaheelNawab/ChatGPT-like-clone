
import streamlit as st
from openai import OpenAI

st.set_page_config(
    page_title="AI Chatbot",
    page_icon="🤖"
)

st.title("🤖 Conversational AI Chatbot")
st.caption("Powered by Groq AI")
# Sidebar
with st.sidebar:     
    if st.button("➕ New Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.title("🤖 ChatGPT-like clone")
    st.write("Welcome to your personal AI assistant!")

    st.divider()

    st.subheader("About")
    st.write("This chatbot is built using Python, Streamlit and Groq AI.")

    st.subheader("Model")
    st.write("OpenAI GPT-OSS 120B")

    st.divider()
    st.write("Developed as a Conversational AI project.")
    st.divider()
st.caption("Created by Mohd Abdul Raheel Nawab | CSE | 160524733129 | 2024-2028")
client = OpenAI(
    api_key=st.secrets["GROQ_API_KEY"],
    base_url="https://api.groq.com/openai/v1"
)

if "messages" not in st.session_state:
    st.session_state.messages = []

# System instructions
system_prompt = {
    "role": "system",
    "content": """
    You are a friendly and intelligent AI assistant.
    Give clear, simple and helpful answers.
    Explain difficult topics step by step.
    Use examples when necessary.
    Be polite and professional.
    """
}

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
if prompt := st.chat_input("Ask me anything..."):

    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):

            stream = client.chat.completions.create(
                model="openai/gpt-oss-120b",
                messages=[system_prompt] + st.session_state.messages,
                stream=True
            )

            response = st.write_stream(stream)

    st.session_state.messages.append(
        {"role": "assistant", "content": response}
    )

# Clear chat
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()

