from agents.adk_agent import Agent
import google.generativeai as genai

class SummarizerAgent(Agent):
    def __init__(self):
        super().__init__("summarizer")

    def run(self, text, extracted):
        model = genai.GenerativeModel("gemini-flash-latest")

        prompt = f"""
Summarize the invoice in ONE short human-friendly sentence.

Extracted fields:
{extracted}

Document:
{text}

Write a clear and meaningful summary.
"""

        result = model.generate_content(prompt)

        # Safe extraction of text (prevents crash)
        summary = "Summary unavailable."

        try:
            if result.candidates and result.candidates[0].content.parts:
                summary = result.candidates[0].content.parts[0].text.strip()
        except:
            summary = "Summary unavailable due to model filtering."

        self.memory["last_summary"] = summary
        return summary
