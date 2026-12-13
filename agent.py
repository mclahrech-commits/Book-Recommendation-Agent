import os
import json
import time
from dotenv import load_dotenv
from openai import OpenAI
from tools import search_books

load_dotenv()
llm = OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
)
MODEL = os.environ["LLM_MODEL"]

TOOLS = [{
    "type": "function",
    "function": {
        "name": "search_books",
        "description": "Search a Goodreads books table by author, title, rating, "
                       "page count and year. Returns up to `limit` books.",
        "parameters": {
            "type": "object",
            "properties": {
                "author": {"type": "string", "description": "Author name, e.g. 'Stephen King'"},
                "title_contains": {"type": "string", "description": "Word inside the title"},
                "min_rating": {"type": "number", "description": "Minimum average rating, 0-5"},
                "max_pages": {"type": "integer", "description": "Maximum number of pages"},
                "min_pages": {"type": "integer", "description": "Minimum number of pages"},
                "year_from": {"type": "integer", "description": "Earliest publication year"},
                "year_to": {"type": "integer", "description": "Latest publication year"},
                "limit": {"type": "integer", "description": "How many books to return"},
            },
        },
    },
}]

SYSTEM = (
    "You are a book recommendation assistant. For any question about books, "
    "ALWAYS call search_books and answer ONLY from its results. Never invent "
    "books. If the results are empty, say nothing matched and suggest relaxing "
    "a filter. Reply in the same language as the user."
)

def run_tool(name, args):
    if name == "search_books":
        return search_books(**args)
    return {"error": f"unknown tool {name}"}

def call_llm(history):
    for attempt in range(4):
        try:
            return llm.chat.completions.create(
                model=MODEL, messages=history, tools=TOOLS, temperature=0.2
            ).choices[0].message
        except Exception as e:
            print(f"  (LLM error: {type(e).__name__}, retry {attempt + 1}/4)")
            time.sleep(3 * (attempt + 1))
    return None

def chat(history):
    for _ in range(4):
        msg = call_llm(history)
        if msg is None:
            return "The AI service is busy. Please try again."
        if not msg.tool_calls:
            return msg.content
        history.append(msg)
        for call in msg.tool_calls:
            args = json.loads(call.function.arguments)
            print(f"  [tool] {call.function.name}({args})")
            result = run_tool(call.function.name, args)
            history.append({
                "role": "tool",
                "tool_call_id": call.id,
                "content": json.dumps(result, default=str),
            })
    return "Sorry, I could not finish that request."

if __name__ == "__main__":
    history = [{"role": "system", "content": SYSTEM}]
    while True:
        q = input("\nYou (or 'exit'): ").strip()
        if q.lower() == "exit":
            break
        history.append({"role": "user", "content": q})
        answer = chat(history)
        history.append({"role": "assistant", "content": answer})
        print("\n" + answer)