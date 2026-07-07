import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"\
)






if "messages" not in st.session_state:
    st.session_state.messages= []
   
   

    st.session_state.messages=[
            {"role": "system",
             "content":"Always be effecient, be straighforward"
            }
        ]





user_input = st.chat_input("Type your message")
if user_input:
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    }
    )

    response= client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages= st.session_state.messages
)



    answer = response.choices[0].message.content


    st.session_state.messages.append(
    {
        "role":"assistant",
        "content":answer
    }
    )
#title_Swap
chat_has_started = len(st.session_state.messages)

if chat_has_started>1:

         st.markdown(
    """
    <h1 style="
        text-align: left;
        margin-top: -55px;
        margin-left: -370px;
        font-size : 40px;
    ">
        👾 Tecna
    </h1>
    """,
    unsafe_allow_html=True
)
else:
      st.markdown(
    """
    <h1 style="
        text-align: center;
        margin-top: 90px;
        margin-left: 0px;
        font-size : 80px;
    ">
        👾 Tecna
    </h1>
    """,
    unsafe_allow_html=True
)
#DISPLAYYY
for message in st.session_state.messages:
        if message["role"]=="system":
            continue
        if message["role"]=="user":
            with st.chat_message(message["role"]):
                st.write(message["content"])
        elif message["role"]=="assistant":
             with st.chat_message(message["role"]):
                st.write(message["content"])

