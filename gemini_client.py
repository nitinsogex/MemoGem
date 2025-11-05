from google import genai
from config import MODEL, DAILY_LIMIT
import cache

client = genai.Client()

def ask_gemini(query: str, context_snippets=None, model: str = MODEL) -> str:
    """Call Gemini with a simple prompt; check quota before calling."""
    if cache.check_quota() >= DAILY_LIMIT:
        raise RuntimeError("Daily free-tier quota reached.")
    system = "You are a concise assistant. Answer briefly with bullet points when appropriate."
    ctx = ""
    if context_snippets:
        ctx = "\n\n".join(f"Context {i+1}:\n{p}" for i, p in enumerate(context_snippets))
    prompt = f"{system}\n\n{ctx}\n\nUser question:\n{query}\n\nAnswer:"
    response = client.models.generate_content(model=model, contents=prompt)
    answer = response.text.strip()
    cache.increment_usage()
    return answer