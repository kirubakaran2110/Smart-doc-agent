# orchestrator/adk_orchestrator.py
import os
import json
from tools.pdf_tool import load_text
from agents.extractor_agent_adk import ExtractorAgent
from agents.summarizer_agent_adk import SummarizerAgent
from agents.verifier_agent_adk import VerifierAgent

def run_pipeline(input_path: str, out_prefix: str = "outputs/output"):
    print("ADK Orchestrator starting...")
    text = load_text(input_path)
    print(f"Loaded document length: {len(text)} chars")

    extractor = ExtractorAgent()
    summarizer = SummarizerAgent()
    verifier = VerifierAgent()

    extracted = extractor.run(text)
    print("Extractor output:", extracted)

    summary = summarizer.run(text, extracted)
    print("Summary preview:", (summary or "")[:200])

    verification = verifier.run(extracted, summary)
    print("Verification:", verification)

    # Ensure output dir
    out_dir = os.path.dirname(out_prefix)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)

    # Save outputs (UTF-8 safe)
    with open(out_prefix + ".json", "w", encoding="utf-8") as f:
        json.dump(extracted, f, indent=2, ensure_ascii=False)
    with open(out_prefix + "_summary.txt", "w", encoding="utf-8") as f:
        f.write(summary or "")
    with open(out_prefix + "_verification.json", "w", encoding="utf-8") as f:
        json.dump(verification, f, indent=2, ensure_ascii=False)

    print("ADK pipeline finished. Outputs saved to", out_prefix + "*")

if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python adk_orchestrator.py <input-file>")
        sys.exit(1)
    run_pipeline(sys.argv[1])
