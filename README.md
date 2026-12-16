# AI Business Data & Document Assistant

An interactive web application built with **Python**, **Streamlit**, **Pandas**, and the **Gemini API** that lets users upload CSV financial/sales reports or PDF documents and ask plain-English questions to get grounded summaries and anomaly detection.

## Features
- **CSV & PDF Ingestion:** Parses tabular CSV datasets with statistical summaries (`Pandas`) and extracts multi-page PDF text (`PyPDF`).
- **Grounded Q&A:** Uses `gemini-2.5-flash` with strict system instructions to answer strictly from uploaded records without fabricating figures.
- **Zero-Frontend Setup:** Clean web UI built completely in Python using Streamlit.

## Quickstart
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Run the app:
   ```bash
   streamlit run app.py
   ```
3. Enter your Gemini API key in the sidebar, upload a CSV or PDF file, and start asking questions.
