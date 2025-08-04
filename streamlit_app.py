import streamlit as st
from faq_chatbot import chatbot

st.set_page_config(page_title="Simple FAQ Chatbot", layout="centered")

st.title("🤖 Simple FAQ Chatbot")
st.markdown("Ask a question — get answers from our FAQ or AI fallback!")

# Input box
query = st.text_input("❓ Ask your question:")

# Button to trigger chatbot
if st.button("Get Answer"):
    if not query.strip():
        st.warning("Please enter a valid question.")
    else:
        with st.spinner("Thinking..."):
            answer = chatbot(query)
            st.markdown("### 💬 Answer:")
            st.markdown(answer)