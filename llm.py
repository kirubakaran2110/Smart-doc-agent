import os

# Try to import Gemini SDK
try:
    import google.generativeai as genai
except ImportError:
    genai = None

def call_llm(prompt: str, max_tokens: int = 256) -> str:
    provider = os.environ.get("LLM_PROVIDER", "mock").lower()

    # ------------------
    # MOCK MODE
    # ------------------
    if provider == "mock":
        return f"[MOCK LLM RESPONSE]\n{prompt[:300]}..."

    # ------------------
    # GEMINI MODE
    # ------------------
    if provider == "gemini":
        if genai is None:
            return "[ERROR] Gemini SDK not installed."

        api_key = os.environ.get("GOOGLE_API_KEY")
        if not api_key:
            return "[ERROR] GOOGLE_API_KEY not set."

        # Correct initialization for SDK 0.8.x
        genai.configure(api_key=api_key)

        try:
            model = genai.GenerativeModel("gemini-2.5-flash")

            response = model.generate_content(
                prompt,
                generation_config={"max_output_tokens": max_tokens}
            )

            if hasattr(response, "text"):
                return response.text

            return str(response)

        except Exception as e:
            return f"[GEMINI ERROR] {str(e)}"

    # ------------------
    # UNKNOWN PROVIDER
    # ------------------
    return "[UNSUPPORTED_LLM_PROVIDER]"
