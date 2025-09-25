import streamlit as st
import requests
import json

st.title("💬 Local LLM Chat (Ollama + Streamlit)")

# Session state for chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# User input
user_input = st.text_input("Enter your question:")

if st.button("Send"):
    if user_input.strip() != "":
        # Save user query
        st.session_state.messages.append({"role": "user", "content": user_input})

        # Call Ollama API with streaming
        response = requests.post(
            "http://localhost:11434/api/generate",
            json={"model": "gemma:2b", "prompt": user_input},
            stream=True,
        )

        full_response = ""
        for line in response.iter_lines():
            if line:
                data = json.loads(line.decode("utf-8"))
                if "response" in data:
                    full_response += data["response"]

        # Save model answer
        st.session_state.messages.append({"role": "assistant", "content": full_response})

# Display chat history
st.subheader("Chat History")
for msg in st.session_state.messages:
    role = "🧑 You" if msg["role"] == "user" else "🤖 LLM"
    st.markdown(f"**{role}:** {msg['content']}")

# Reset button
if st.button("Reset Chat"):
    st.session_state.messages = []
