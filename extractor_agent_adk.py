from agents.adk_agent import Agent
import google.generativeai as genai
import json


class ExtractorAgent(Agent):
    def __init__(self):
        super().__init__("extractor")

    def run(self, text: str):
        model = genai.GenerativeModel("gemini-flash-latest")

        # Strong extraction prompt for PDFs / messy OCR text
        prompt = f"""
You are an expert invoice information extraction system.

Extract EXACTLY these fields:
- invoice_number
- date
- amount
- company

Rules:
- Invoice number often looks like INV-123, ACM-5510, #A101, etc.
- Date may appear as DD/MM/YYYY, DD-MM-YYYY, or similar.
- Amount is the TOTAL AMOUNT DUE (₹9,000, 9000, Rs. 9000, etc.)
- Company name is usually the header or title at the top.

If a field is missing, return null.

Return ONLY valid JSON.
Do NOT wrap the JSON in ```json or triple backticks.

Document text:
{text}
"""

        # Call Gemini
        result = model.generate_content(prompt)

        # Get raw text response safely
        raw = ""
        try:
            if result.candidates and result.candidates[0].content.parts:
                raw = result.candidates[0].content.parts[0].text
            else:
                raw = result.text if hasattr(result, "text") else ""
        except:
            raw = result.text if hasattr(result, "text") else ""

        # Clean Markdown code fences if present
        raw = raw.replace("```json", "")
        raw = raw.replace("```", "")
        raw = raw.strip()

        # JSON Parsing with fallback
        try:
            extracted = json.loads(raw)
        except Exception:
            extracted = {
                "error": "Invalid JSON response",
                "raw_response": raw
            }

        self.memory["last_extraction"] = extracted
        return extracted
