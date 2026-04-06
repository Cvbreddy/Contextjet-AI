import streamlit as st
import os
from query.query import query_chroma
from llm.ask import ask_ollama

st.title("Ask Your Documents (Local)")

persist_dir = st.text_input("ChromaDB directory", value="chroma_db")
question = st.text_area("Your question")
model = st.text_input("Ollama model", value="llama3")

if st.button("Ask") and question:
    results = query_chroma(question, persist_dir)
    context = "\n---\n".join([f"[{r['meta']['file']}] {r['text']}" for r in results])
    st.subheader("Context Passages:")
    for r in results:
        st.markdown(f"**{r['meta']['file']}**: {r['text']}")
    st.subheader("Answer:")
    answer = ask_ollama(question, context, model)
    st.write(answer)
