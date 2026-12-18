
import os
from io import BytesIO

import streamlit as st
from dotenv import load_dotenv
from pypdf import PdfReader
from docx import Document

from ats_resume_analyzer.crew import AtsResumeAnalyzerCrew

load_dotenv()

st.set_page_config(
    page_title="ATS Resume Analyzer",
    page_icon="📄",
    layout="centered"
)

st.title("📄 ATS Resume Analyzer")
st.write(
    "Upload your resume and let our AI agents analyse "
    "your skills, strengths, weaknesses and ATS compatibility."
)

st.info("Supported formats: PDF, DOCX and TXT")

uploaded_file = st.file_uploader(
    "Upload your resume",
    type=["pdf", "docx", "txt"]
)

def extract_text(file):
    file_bytes = file.getvalue()
    filename = file.name.lower()

    if filename.endswith(".pdf"):
        reader = PdfReader(BytesIO(file_bytes))
        return "\n".join(
            page.extract_text() or "" for page in reader.pages
        )

    elif filename.endswith(".docx"):
        document = Document(BytesIO(file_bytes))
        return "\n".join(
            paragraph.text for paragraph in document.paragraphs
        )

    elif filename.endswith(".txt"):
        return file_bytes.decode("utf-8", errors="replace")

    return ""


if uploaded_file is not None:
    st.success(f"Uploaded: {uploaded_file.name}")

    if st.button("Analyze Resume", type="primary"):
        if not os.getenv("GEMINI_API_KEY"):
            st.error("OpenAI API key is missing. Please configure it.")
        else:
            try:
                with st.spinner("Our AI agents are analysing your resume..."):

                    resume_text = extract_text(uploaded_file)

                    if not resume_text.strip():
                        st.error(
                            "No readable text found. "
                            "Please upload a text-based PDF, DOCX or TXT file."
                        )
                    else:
                        crew = AtsResumeAnalyzerCrew().crew()

                        result = crew.kickoff(
                            inputs={
                                "resume_text": resume_text,
                                "resume_file_path": ""
                            }
                        )

                        st.session_state["analysis_result"] = result.raw

            except Exception as error:
                st.error(f"Analysis failed: {error}")

if "analysis_result" in st.session_state:
    st.divider()
    st.subheader("Your ATS Analysis Report")
    st.markdown(st.session_state["analysis_result"])

st.caption(
    "Note: AI-generated ATS feedback is an estimate, "
    "not a guarantee of passing an actual ATS or getting hired."
)
