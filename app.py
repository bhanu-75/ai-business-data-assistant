import streamlit as st
import pandas as pd
from google import genai
from pypdf import PdfReader
import os

st.set_page_config(page_title="AI Business Data & Document Assistant", page_icon="📊", layout="wide")
st.title("📊 AI Business Data & Document Assistant")
st.markdown("Upload a **CSV report** or **PDF document** and ask plain-English questions to get grounded summaries and anomaly alerts.")

api_key = st.sidebar.text_input("Enter your Gemini API Key", type="password")
if not api_key:
    api_key = os.getenv("GEMINI_API_KEY", "")

uploaded_file = st.file_uploader("Upload CSV or PDF", type=["csv", "pdf"])

context_text = ""
if uploaded_file is not None:
    if uploaded_file.name.endswith(".csv"):
        df = pd.read_csv(uploaded_file)
        st.subheader("Data Preview")
        st.dataframe(df.head(10), use_container_width=True)
        stats = df.describe(include="all").to_string()
        sample = df.head(50).to_csv(index=False)
        context_text = f"CSV Summary Statistics:\n{stats}\n\nSample Rows:\n{sample}"
    elif uploaded_file.name.endswith(".pdf"):
        reader = PdfReader(uploaded_file)
        pages = []
        for idx, page in enumerate(reader.pages):
            text = page.extract_text() or ""
            pages.append(f"--- Page {idx + 1} ---\n{text}")
        context_text = "\n".join(pages)
        st.success(f"Extracted text from {len(reader.pages)} PDF page(s).")

question = st.text_input("Ask a question about your uploaded file:", placeholder="e.g., Summarize key trends and flag any unusual numbers.")

if st.button("Analyze") and uploaded_file and question:
    if not api_key:
        st.error("Please provide a valid Gemini API Key in the sidebar.")
    else:
        with st.spinner("Analyzing data..."):
            client = genai.Client(api_key=api_key)
            prompt = (
                "You are a precise business data analyst. Answer the user's question ONLY using the provided data. "
                "Do not fabricate numbers. If the answer is not in the data, state that clearly.\n\n"
                f"DATA:\n{context_text[:25000]}\n\n"
                f"QUESTION: {question}"
            )
            response = client.models.generate_content(
                model="gemini-2.5-flash",
                contents=prompt
            )
            st.subheader("Analysis Result")
            st.write(response.text)
