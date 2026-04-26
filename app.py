#libs
import streamlit as st
from langchain_core.prompts import PromptTemplate
from langchain_openai import ChatOpenAI, OpenAI

st.title(' WEB APP َAI ')
st.divider()

st.write("Enter your prompt and get a helpful response")

prompt=st.text_input("Enter your prompt here:")

st.divider()

if prompt:
    st.balloons()

    st.write(f"You Entered: {prompt}")
    llm=llm = ChatOpenAI(
    api_key="YOUR API KEY_HERE",
        model="gpt-4.1-mini",
        temperature=0.7
    )
    template="You are  a helpful assistant. Answer this prompt in this way: {user_prompt}"
    prompt_template = PromptTemplate(
        input_variables=["user_prompt"],
        template=template
    )

    chain = prompt_template | llm
    try:
        response = chain.invoke({"user_prompt": prompt})
        st.write("Assistant:")
        st.write(response.content)

    except Exception as e:
        st.error(e)
