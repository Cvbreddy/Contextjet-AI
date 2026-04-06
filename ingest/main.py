import os
import fitz  # PyMuPDF
import pdfplumber

SUPPORTED_EXTENSIONS = ['.pdf', '.txt']


def extract_text_from_pdf(filepath):
    """Extract text from a PDF file using PyMuPDF, fallback to pdfplumber."""
    try:
        doc = fitz.open(filepath)
        text = "\n".join(page.get_text() for page in doc)
        doc.close()
        return text
    except Exception:
        with pdfplumber.open(filepath) as pdf:
            return "\n".join(page.extract_text() or '' for page in pdf.pages)


def extract_text_from_txt(filepath):
    with open(filepath, 'r', encoding='utf-8', errors='ignore') as f:
        return f.read()


def load_documents(folder):
    """Yield (filename, text) for all supported files in the folder."""
    for root, _, files in os.walk(folder):
        for file in files:
            ext = os.path.splitext(file)[1].lower()
            if ext in SUPPORTED_EXTENSIONS:
                path = os.path.join(root, file)
                if ext == '.pdf':
                    text = extract_text_from_pdf(path)
                else:
                    text = extract_text_from_txt(path)
                yield file, text


def chunk_text(text, chunk_size=500, overlap=100):
    """Split text into overlapping chunks."""
    words = text.split()
    chunks = []
    i = 0
    while i < len(words):
        chunk = words[i:i+chunk_size]
        chunks.append(' '.join(chunk))
        i += chunk_size - overlap
    return chunks

if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="Ingest documents from a folder.")
    parser.add_argument('--folder', required=True, help='Folder containing documents')
    parser.add_argument('--out', default='ingest_output', help='Output folder for chunks')
    args = parser.parse_args()

    os.makedirs(args.out, exist_ok=True)
    for filename, text in load_documents(args.folder):
        chunks = chunk_text(text)
        for idx, chunk in enumerate(chunks):
            out_path = os.path.join(args.out, f"{filename}_chunk{idx}.txt")
            with open(out_path, 'w', encoding='utf-8') as f:
                f.write(chunk)
    print(f"Ingested and chunked documents from {args.folder} into {args.out}")
