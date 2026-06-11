import streamlit as st

from utils.pdf_extractor import extract_pdf_text
from utils.info_extractor import extract_info

st.title("📄 Intelligent Form Auto-Filler")

uploaded_file = st.file_uploader(
    "Upload PDF",
    type=["pdf"]
)

if uploaded_file:

    text = extract_pdf_text(uploaded_file)

    st.subheader("Extracted Text")
    st.text(text)

    data = extract_info(text)

    st.subheader("Auto Filled Form")

    name = st.text_input("Name", data.get("name", ""))
    email = st.text_input("Email", data.get("email", ""))
    phone = st.text_input("Phone", data.get("phone", ""))

    if st.button("Submit"):
        st.success("Form Submitted Successfully")