import streamlit as st
from utils import extract_text_from_pdf

# Page settings
st.set_page_config(
    page_title="AI Legal Contract Analyzer",
    page_icon="📄"
)

# Title
st.title("📄 AI Legal Contract Analyzer")
st.write("Upload your legal contract and extract its text for analysis.")

# Upload PDF
uploaded_file = st.file_uploader(
    "Choose a Contract PDF",
    type=["pdf"]
)

# Analyze Button
if uploaded_file is not None:

    if st.button("Analyze Contract"):

        with st.spinner("Reading the contract..."):

            extracted_text = extract_text_from_pdf(uploaded_file)

        if extracted_text.strip():

            st.success("Contract text extracted successfully!")

            st.write(f"**Total Characters:** {len(extracted_text)}")

            st.subheader("Extracted Contract")

            st.text_area(
                "Contract Content",
                extracted_text,
                height=400
            )

        else:
            st.error("No readable text was found in the uploaded PDF.")