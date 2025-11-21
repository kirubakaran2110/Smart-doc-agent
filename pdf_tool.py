import pdfplumber
from PyPDF2 import PdfReader

def load_text(path):
    if path.endswith(".txt"):
        return open(path, "r", encoding="utf-8").read()

    if path.endswith(".pdf"):
        try:
            text_blocks = []
            with pdfplumber.open(path) as pdf:
                for page in pdf.pages:
                    t = page.extract_text()
                    if t:
                        # Fix common PDF extraction artifacts
                        t = t.replace("\xa0", " ")   # remove non-breaking spaces
                        t = t.replace(" .", ".")      # fix broken punctuation
                        t = t.replace("  ", " ")       # fix extra spaces
                        text_blocks.append(t)

            cleaned = "\n".join(text_blocks)
            return cleaned

        except Exception:
            # fallback method
            reader = PdfReader(path)
            pages = []
            for page in reader.pages:
                t = page.extract_text() or ""
                t = t.replace("\xa0", " ").replace("  ", " ")
                pages.append(t)
            return "\n".join(pages)
