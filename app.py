import streamlit as st
from agent import chat, SYSTEM

st.set_page_config(page_title="Book Agent", page_icon="📚")
st.title("📚 Book Recommendation Agent")
st.caption("Ask about books. The agent searches a Goodreads table of ~10,000 books.")

if "history" not in st.session_state:
    st.session_state.history = [{"role": "system", "content": SYSTEM}]
    st.session_state.shown = []

for m in st.session_state.shown:
    with st.chat_message(m["role"]):
        st.markdown(m["content"])

q = st.chat_input("e.g. short books under 200 pages rated above 4.3")
if q:
    st.session_state.shown.append({"role": "user", "content": q})
    with st.chat_message("user"):
        st.markdown(q)

    st.session_state.history.append({"role": "user", "content": q})
    with st.chat_message("assistant"):
        with st.spinner("Searching..."):
            answer = chat(st.session_state.history)
        st.markdown(answer)

    st.session_state.history.append({"role": "assistant", "content": answer})
    st.session_state.shown.append({"role": "assistant", "content": answer})