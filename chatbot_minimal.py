import streamlit as st
from langchain_core.messages import AIMessage, HumanMessage
from langchain_openai import ChatOpenAI
from langchain_core.output_parsers import StrOutputParser
from langchain_core.prompts import ChatPromptTemplate
from langchain.chains import LLMChain   # <- تعديل هنا
from dotenv import load_dotenv
import os
 
# تحميل المتغيرات من ملف .env
load_dotenv()
api_key = os.getenv("API_KEY")
if not api_key:
    raise ValueError("API key is not found. Please set API_KEY in your environment or .env file.")
 
# إعداد صفحة Streamlit
st.set_page_config(page_title="Streaming bot", page_icon="🤖")
st.title("Streaming bot")
 
# دالة للحصول على الرد
def get_response(user_query, chat_history):
    template = """
    You are a helpful assistant. Answer the following questions considering the history of the conversation:
 
    Chat history: {chat_history}
 
    User question: {user_question}
    """
    prompt = ChatPromptTemplate.from_template(template)
    llm = ChatOpenAI(api_key=api_key)
   
    # إنشاء سلسلة باستخدام LLMChain لتجنب مشاكل RunnableSequence
    chain = LLMChain(llm=llm, prompt=prompt, output_parser=StrOutputParser())
   
    # تشغيل السلسلة للحصول على الرد
    return chain.run({
        "chat_history": chat_history,
        "user_question": user_query
    })
 
# تهيئة session state
if "chat_history" not in st.session_state:
    st.session_state.chat_history = [
        AIMessage(content="Hello, I am a bot. How can I help you?"),
    ]
 
# عرض المحادثة السابقة
for message in st.session_state.chat_history:
    if isinstance(message, AIMessage):
        with st.chat_message("AI"):
            st.write(message.content)
    elif isinstance(message, HumanMessage):
        with st.chat_message("Human"):
            st.write(message.content)
 
# إدخال المستخدم
user_query = st.chat_input("Type your message here...")
if user_query:
    st.session_state.chat_history.append(HumanMessage(content=user_query))
    with st.chat_message("Human"):
        st.markdown(user_query)
    with st.chat_message("AI"):
        response = get_response(user_query, st.session_state.chat_history)
        st.write(response)
    st.session_state.chat_history.append(AIMessage(content=response))
 