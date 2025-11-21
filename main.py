import os
import json
from tools.pdf_tool import load_text
from agents.extractor_agent import extract_fields
from agents.summarizer_agent import summarize
from agents.verifier_agent import verify

def run(input_path):
    print(">>> Script started")
    print(">>> Input path received:", input_path)

    if not os.path.exists(input_path):
        print(">>> ERROR: File not found!")
        return

    text = load_text(input_path)
    print(">>> Loaded text length:", len(text))

    extracted = extract_fields(text)
    summary = summarize(text)
    verification = verify(extracted, summary)

    # Save outputs
    with open("outputs/output.json", "w") as f:
        json.dump(extracted, f, indent=2)

    with open("outputs/output_summary.txt", "w", encoding="utf-8") as f:

        f.write(summary)

    with open("outputs/output_verification.json", "w") as f:
        json.dump(verification, f, indent=2)

    print(">>> DONE. Check outputs/ folder.")


if __name__ == "__main__":
    import sys
    if len(sys.argv) < 2:
        print("Usage: python main.py <path-to-file>")
        exit()
    run(sys.argv[1])
