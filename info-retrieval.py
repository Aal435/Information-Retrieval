import os
import re
from collections import Counter
from docx import Document
from PyPDF2 import PdfReader


def read_txt(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()

def read_docx(path):
    doc = Document(path)
    return "\n".join([para.text for para in doc.paragraphs])

def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        extracted = page.extract_text()
        if extracted:
            text += extracted + "\n"
    return text

def tokenize(text):
    text = text.lower()
    text = re.sub(r"[^\w\s]", "", text)
    return text.split()

def clean_query(words):
    cleaned = []
    for w in words:
        w = w.lower()
        w = re.sub(r"[^\w\s]", "", w)  # hapus tanda baca
        if w.strip():
            cleaned.append(w)
    return cleaned

def read_directory(directory):
    supported = [".txt", ".docx", ".pdf"]
    files = []

    for filename in os.listdir(directory):
        ext = os.path.splitext(filename)[1].lower()
        if ext in supported:
            files.append(os.path.join(directory, filename))

    return files


def count_search_words(path, search_words):
    ext = os.path.splitext(path)[1].lower()

    if ext == ".txt":
        content = read_txt(path)
    elif ext == ".docx":
        content = read_docx(path)
    elif ext == ".pdf":
        content = read_pdf(path)
    else:
        return {}

    tokens = tokenize(content)
    freq = Counter(tokens)

    result = {}

    for word in search_words:
        w = word.lower()
        result[w] = freq[w] if w in freq else 0

    return result


if __name__ == "__main__":

    folder = input("Masukkan path direktori: ")

    search_input = input("Masukkan kata yang ingin dicari: ").strip()
    raw_words = search_input.split()
    search_words = clean_query(raw_words)

    files = read_directory(folder)

    print("\n=== HASIL PENCARIAN ===\n")
    print(f"Path: {folder}\n")

    for i, file in enumerate(files, start=1):
        print(f"({i}) {os.path.basename(file)}")
        print("Mengandung kata:")

        word_counts = count_search_words(file, search_words)

        for w, c in word_counts.items():
            print(f"{w} = {c}")

        print()
