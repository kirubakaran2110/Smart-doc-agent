# agents/verifier_agent_adk.py
from agents.adk_agent import Agent
from typing import Dict

class VerifierAgent(Agent):
    def __init__(self):
        super().__init__("verifier")

    def run(self, extracted: Dict[str, str], summary: str) -> Dict:
        checks = []
        fields = ["invoice_number", "date", "amount", "company"]
        present_count = 0
        for f in fields:
            present = f in extracted and bool(extracted[f])
            if present:
                present_count += 1
            checks.append({"field": f, "present": present, "value": extracted.get(f)})
        amount = extracted.get("amount", "")
        amount_in_summary = amount and (amount in summary)
        confidence = round((present_count / len(fields)) * 100, 1)
        result = {
            "checks": checks,
            "amount_in_summary": bool(amount_in_summary),
            "confidence": confidence
        }
        self.memory["last_verification"] = result
        return result
