# 📄 Smart Document Automation (Multi-Agent AI with Gemini)

A multi-agent AI system that automatically **extracts key fields from documents**, **summarizes the content**, and **verifies the accuracy** using Google Gemini and a clean multi-agent architecture.

This project was built as part of the **Agents Intensive Capstone Project**.

---

## 🚀 Features

### ✅ Multi-Agent Architecture  
- **Extractor Agent** → Extracts invoice number, date, amount, company  
- **Summarizer Agent** → Generates a clean one-sentence summary  
- **Verifier Agent** → Confirms accuracy + provides confidence score  

### ✅ Document Processing  
- Supports **PDF (.pdf)** and **Text (.txt)**  
- Automatic text cleaning from messy PDFs  
- Structured JSON output

### ✅ LLM Integration  
- Powered by **Google Gemini Flash** (fast + reliable)  
- Handles poorly-formatted documents  
- Robust JSON parsing (safe even with markdown-fenced output)

### ✅ Outputs  
- `output.json` → Extracted fields  
- `output_summary.txt` → Summary  
- `output_verification.json` → Verification results  

---




---

## 🔧 Installation

  1. Clone Repository

  ```bash
           git clone https://github.com/kirubakaran2110/smart-doc-agent.git
           cd smart-doc-agent
  ```
  2. Install Dependencies
   
   ``` bash
           pip install -r requirements.txt
   ```
  3. Setting Your Gemini API Key
    Windows (PowerShell)
    
  ```bash
           $env:LLM_PROVIDER="gemini"
           $env:GOOGLE_API_KEY="YOUR_API_KEY_HERE"
  ```
  4.▶️ Running the Pipeline

``` bash
           python -m orchestrator.adk_orchestrator sample_docs/invoice3.pdf
```
  example output 
        ADK Orchestrator starting...
Loaded document length: XXXX chars

Extractor output:

{
  "invoice_number": "ACM-55019",
  
  "date": "22/04/2025",
  
  "amount": "9,000",
  
  "company": "ACME CORPORATION"
  
}

Summary:
ACME CORPORATION issued invoice ACM-55019 on 22/04/2025 for ₹9,000.

Verification:
Confidence: 100%

Outputs are saved in:
```bash
       outputs/
```

## 🛠 Technologies Used

Python 3.12

Google Gemini Flash

Agent Development Kit (ADK-style architecture)

PDFPlumber + PyPDF2

Multi-Agent Patterns (Extractor → Summarizer → Verifier)

## 🚀 Future Improvements

OCR support for scanned documents

Invoice type classification

Support for receipts, bank statements, contracts

Web dashboard for uploads

Cloud Run / Agent Engine deployment

Enterprise integration (ERP/CRM)









