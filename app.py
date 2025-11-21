import streamlit as st
from src.rag_pipeline import rag_pipeline

st.set_page_config(page_title="Customer Assistant", page_icon="🤖")

st.title("🤖 Customer Assistant Chatbot")

if "chat_history" not in st.session_state:
    st.session_state.chat_history = []
    st.session_state.chat_history.append({
        "role": "assistant",
        "text": "Halo 👋, saya asisten virtual. Silakan tanya apa saja!"
    })

user_query = st.chat_input("Ketik pertanyaanmu di sini...")

if user_query:
    with st.spinner("Sedang mencari jawaban..."):
        answer = rag_pipeline(user_query)

    st.session_state.chat_history.append({"role": "user", "text": user_query})
    st.session_state.chat_history.append({"role": "assistant", "text": answer})

for msg in st.session_state.chat_history:
    if msg["role"] == "user":
        st.chat_message("user").write(msg["text"])
    else:
        st.chat_message("assistant").write(msg["text"])


