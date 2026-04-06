import requests
import os

def ask_ollama(question, context, model="llama3"):
    prompt = f"""
You are a legal document assistant. Use ONLY the provided context to answer the question. If the answer is not in the context, say so.

Context:
{context}

Question: {question}
Answer (with references):
"""
    response = requests.post(
        "http://localhost:11434/api/generate",
        json={"model": model, "prompt": prompt, "stream": False}
    )
    return response.json()["response"]

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Ask a question using Ollama and context.")
    parser.add_argument('--question', required=True)
    parser.add_argument('--context', required=True, help='Path to txt file with context')
    parser.add_argument('--model', default='llama3')
    args = parser.parse_args()
    with open(args.context, 'r') as f:
        context = f.read()
    answer = ask_ollama(args.question, context, args.model)
    print(answer)
