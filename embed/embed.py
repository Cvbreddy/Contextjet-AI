from sentence_transformers import SentenceTransformer
import numpy as np
import os
import glob
import pickle

MODEL_NAME = 'all-MiniLM-L6-v2'  # Small, fast, local


def embed_chunks(chunk_folder, out_path='embeddings.pkl'):
    model = SentenceTransformer(MODEL_NAME)
    chunk_files = glob.glob(os.path.join(chunk_folder, '*.txt'))
    texts = []
    meta = []
    for file in chunk_files:
        with open(file, 'r', encoding='utf-8') as f:
            texts.append(f.read())
            meta.append({'file': os.path.basename(file)})
    embeddings = model.encode(texts, show_progress_bar=True)
    with open(out_path, 'wb') as f:
        pickle.dump({'embeddings': embeddings, 'meta': meta, 'texts': texts}, f)
    print(f"Embedded {len(texts)} chunks. Saved to {out_path}")

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Embed text chunks.")
    parser.add_argument('--chunks', required=True, help='Folder with chunked txt files')
    parser.add_argument('--out', default='embeddings.pkl', help='Output pickle file')
    args = parser.parse_args()
    embed_chunks(args.chunks, args.out)
