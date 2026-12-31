import streamlit as st
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.prompts import PromptTemplate
from dotenv import load_dotenv
load_dotenv()

model = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash"
)

st.title("AI Paper Summarizer")

papers = [
    "Attention Is All You Need",
    "BERT",
    "GPT-3",
    "RAG",
    "Deep Learning"
]

paper = st.selectbox("Select Paper", papers)

style = st.selectbox(
    "Summary Style",
    ["Simple", "Technical", "code heavy", "math heavy"]
)

length = st.selectbox(
    "Summary Length",
    ["Short", "Medium", "Long"]
)

if st.button("Summarize"):

    template = """
    Summarize the following AI research paper.

    Paper: {paper}
    Style: {style}
    Length: {length}
    """

    prompt_template = PromptTemplate.from_template(template)

    prompt = prompt_template.format(
        paper=paper,
        style=style,
        length=length
    )

    response = model.invoke(prompt)

    st.subheader("Summary")
    st.markdown(response.content)