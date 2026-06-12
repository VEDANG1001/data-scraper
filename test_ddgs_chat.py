from duckduckgo_search import DDGS
try:
    results = DDGS().chat("What is the capital of India?", model="claude-3-haiku")
    print(results)
except Exception as e:
    print(f"Error: {e}")
