import streamlit as st

st.title("AI Chatbot")



if "messages" not in st.session_state:
    st.session_state.messages= []
st.session_state.messages.append({ "role":"user",
                                  "content":"hello test"})
st.write(st.session_state.messages)



