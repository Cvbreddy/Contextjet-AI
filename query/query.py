import chromadb
from sentence_transformers import SentenceTransformer

COLLECTION_NAME = "doc_chunks"
MODEL_NAME = 'all-MiniLM-L6-v2'


def query_chroma(question, persist_dir="chroma_db", top_k=5):
    client = chromadb.PersistentClient(path=persist_dir)
    collection = client.get_collection(COLLECTION_NAME)
    model = SentenceTransformer(MODEL_NAME)
    q_emb = model.encode([question])[0]
    results = collection.query(query_embeddings=[q_emb], n_results=top_k)
    answers = []
    for doc, meta in zip(results['documents'][0], results['metadatas'][0]):
        answers.append({'text': doc, 'meta': meta})
    return answers

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Query ChromaDB index.")
    parser.add_argument('--question', required=True, help='Your question')
    parser.add_argument('--persist', default='chroma_db', help='ChromaDB persist dir')
    parser.add_argument('--topk', type=int, default=5, help='Number of results')
    args = parser.parse_args()
    answers = query_chroma(args.question, args.persist, args.topk)
    for i, ans in enumerate(answers):
        print(f"Result {i+1} (from {ans['meta']['file']}):\n{ans['text']}\n---")
