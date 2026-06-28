import streamlit as st 
import PyPDF2
import io
import os
from langchain_groq import ChatGroq
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage, SystemMessage

load_dotenv()

st.set_page_config(page_title= "AI Resume Critiquer", page_icon="📃", layout="centered")

st.title("AI Resume Critiquer")
st.markdown("Upload your resume and get AI-powered feedback tailored to your needs!")

GROq_API_KEY = os.getenv("GROq_API_KEY")

uploaded_file = st.file_uploader("Upload your file in PDF or TEXT ", type=["pdf", "txt"])
job_role = st.text_input("Enter the job role which you are targetting")

analyze = st.button("Analyze")

def extract_text_From_pdf(pdf_file):
    pdf_reader = PyPDF2.PdfReader(pdf_file)
    text = ""
    for page in pdf_reader.pages:
        text += page.extract_text() + "\n"
    return text

def extract_text_from_file(uploaded_file):
    if uploaded_file.type == "application/pdf":
        return extract_text_From_pdf(io.BytesIO(uploaded_file.read()))
    return uploaded_file.read().decode("utf-8")


if analyze and uploaded_file:
    try:
        file_content = extract_text_from_file(uploaded_file)

        if not file_content.strip():
            st.error("File does not have any content...")
            st.stop()

        prompt = f"""Please analyze this resume and provide constructive feedback.
        Focus on the following aspects:
        1. Content Clarity and impact
        2. Skills Presentation
        3. Experience descriptions
        4. Specific improvements for {job_role if job_role else 'general job applications'}

        Resume content:
        {file_content}

        Please provide your analysis in a cle(ar, structured format with specific recommendations
        """
        
        client = ChatGroq(api_key=GROq_API_KEY, model= "llama-3.3-70b-versatile")
        response = client.invoke([
            SystemMessage(content="You are an expert resume reviewer with years of experience in HR and recruitment."),
            HumanMessage(content=prompt)
        ])
        st.markdown("### Analysis Results")
        st.markdown(response.content)

    except Exception as e:
        st.error(f"An error ocurred: {str(e)} ")