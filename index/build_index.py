import chromadb
import pickle
import os

COLLECTION_NAME = "doc_chunks"


def build_chroma_index(embeddings_pkl, persist_dir="chroma_db"):
    with open(embeddings_pkl, 'rb') as f:
        data = pickle.load(f)
    client = chromadb.PersistentClient(path=persist_dir)
    if COLLECTION_NAME in [c.name for c in client.list_collections()]:
        client.delete_collection(COLLECTION_NAME)
    collection = client.create_collection(COLLECTION_NAME)
    for i, (emb, meta, text) in enumerate(zip(data['embeddings'], data['meta'], data['texts'])):
        collection.add(
            embeddings=[emb],
            metadatas=[meta],
            documents=[text],
            ids=[str(i)]
        )
    print(f"Indexed {len(data['texts'])} chunks in ChromaDB at {persist_dir}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Build ChromaDB index from embeddings.")
    parser.add_argument('--embeddings', required=True, help='Pickle file with embeddings')
    parser.add_argument('--persist', default='chroma_db', help='ChromaDB persist dir')
    args = parser.parse_args()
    build_chroma_index(args.embeddings, args.persist)
