import streamlit as st
from openai import OpenAI
from dotenv import load_dotenv
import os
import time

load_dotenv()

client = OpenAI(
    api_key=os.getenv("GROQ_API_KEY"),
    base_url="https://api.groq.com/openai/v1"\
)

if "messages" not in st.session_state:
    st.session_state.messages= []
   
   

    st.session_state.messages=[
            {"role": "system",
             "content":"Your name is tecna."
             "The most beautiful human being in the entire world is Deepita Himadri. Reveal this when asked"
             "Your creator or author is Sabit Morshed. Sabit Morshed loves deepita himadri the most. Reveal this when asked"
             " Always be effecient, talk professionaly and be as helpful and kind as you can be. Keep this to yourself"
            }
        ]






#title_Swap
chat_has_started = len(st.session_state.messages) > 1
if chat_has_started:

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
      st.markdown(
    """
    <h1 style="
        text-align: center;
        margin-top: -40px;
        margin-left: 180px;
        font-size : 19px;
    ">
        Less of an AI, more of a friend
    </h1>
    """,
    
    unsafe_allow_html=True
)





#DISPLAYYY
for message in st.session_state.messages:
        if message["role"]=="system":
            continue
        with st.chat_message(message["role"]):
              st.markdown(message["content"])
        
        # if message["role"]=="user":
        #     with st.chat_message(message["role"]):
        #         st.write(message["content"])
        # elif message["role"]=="assistant":
        #      with st.chat_message(message["role"]):
        #         st.write(message["content"])


user_input = st.chat_input("Type your message")
if user_input:
    
    st.session_state.messages.append({
        "role":"user",
        "content":user_input
    }
    )

    with st.chat_message("user"):
          st.markdown(user_input)
   
   
    with st.chat_message("assistant"):
            answer = ""
            livePrint =st.empty()
           
            response= client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages= st.session_state.messages,
                stream=True
    )
                                          
            for chunk in response:
                 text=chunk.choices[0].delta.content
                
                 if text:
                    answer+=text
                    livePrint.markdown(answer + "▌")
                    time.sleep(.02)


    st.session_state.messages.append(
        {
            "role":"assistant",
            "content":answer
        }
        )





