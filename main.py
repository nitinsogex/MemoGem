from config import MATCH_THRESHOLD, MODEL
import cache
from fuzzy import lookforcachedquery
from gemini_client import ask_gemini

def getcachedanswer(query):
    # 1) exact
    exact = cache.getexactquery(query)
    if exact:
        _id, q_text, q_norm, q_answer = exact
        return {"id": _id, "query": q_text, "answer": q_answer, "score": 1.0}

    # 2 & 3) normalized + fuzzy via cached rows
    rows = cache.get_all_cached_querys()
    found = lookforcachedquery(query, rows, threshold=MATCH_THRESHOLD)
    if found:
        _id, q_text, q_answer, score = found
        return {"id": _id, "query": q_text, "answer": q_answer, "score": score}
    return None

def answer_query(query, context_snippets=None):
    cached = getcachedanswer(query)
    if cached:
        print(f"→ Using cached answer (matched query: '{cached['query']}', score={cached['score']:.3f})")
        return cached["answer"]
    # call Gemini
    answer = ask_gemini(query, context_snippets=context_snippets, model=MODEL)
    cache.store_cached_answer(query, answer, model=MODEL)
    return answer

def main():
    cache.init_db()
    print("Personal Q&A (Gemini) with fuzzy cache.\n")
    while True:
        q = input("Ask a question: (exit to exit)").strip()
        if not q:
            continue
        try:
            if q == "exit":
                break
            ans = answer_query(q)
            print("\nAnswer:\n", ans, "\n")
        except Exception as e:
            print("ERROR:", e)

if __name__ == "__main__":
    main()