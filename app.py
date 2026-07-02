import streamlit as st
from utils import extract_text_from_pdf

st.set_page_config(page_title="AI Legal Contract Analyzer")

st.title("📄 AI Legal Contract Analyzer")

st.write("Upload a legal contract PDF and extract its text.")

uploaded_file = st.file_uploader(
    "Upload Contract PDF",
    type=["pdf"]
)

if uploaded_file is not None:

    if st.button("Analyze Contract"):

        extracted_text = extract_text_from_pdf(uploaded_file)

        st.success("Text extracted successfully!")

        st.subheader("Extracted Text")

        st.text_area(
            "Contract Content",
            extracted_text,
            height=400
        )