import os
import string
from docx import Document
from PyPDF2 import PdfReader


# -----------------------------
# Fungsi membaca file teks (.txt)
# -----------------------------
def read_txt(path):
    with open(path, "r", encoding="utf-8", errors="ignore") as f:
        return f.read()


# -----------------------------
# Fungsi membaca file .docx
# -----------------------------
def read_docx(path):
    doc = Document(path)
    text = "\n".join([para.text for para in doc.paragraphs])
    return text


# -----------------------------
# Fungsi membaca file .pdf
# -----------------------------
def read_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text


# -----------------------------
# Tokenizing
# -----------------------------
def tokenize(text):
    # Lowercase
    text = text.lower()

    # Remove punctuation
    text = text.translate(str.maketrans("", "", string.punctuation))

    # Split by whitespace
    tokens = text.split()

    return tokens


# -----------------------------
# Fungsi membaca semua file dalam direktori
# -----------------------------
def read_directory(directory):
    supported = [".txt", ".docx", ".pdf"]
    files = []

    for filename in os.listdir(directory):
        ext = os.path.splitext(filename)[1].lower()
        if ext in supported:
            files.append(os.path.join(directory, filename))

    return files


# -----------------------------
# Fungsi utama IR
# -----------------------------
def search_word(directory, search_query):
    files = read_directory(directory)
    total_count = 0
    result_per_file = {}

    search_query = search_query.lower()

    for file in files:
        ext = os.path.splitext(file)[1].lower()

        # Baca isi file sesuai ekstensi
        if ext == ".txt":
            content = read_txt(file)
        elif ext == ".docx":
            content = read_docx(file)
        elif ext == ".pdf":
            content = read_pdf(file)
        else:
            continue

        # Tokenizing
        tokens = tokenize(content)

        # Hitung kemunculan kata
        count = tokens.count(search_query)

        result_per_file[file] = count
        total_count += count

    return result_per_file, total_count


# -------------------------------------
# MAIN PROGRAM
# -------------------------------------
if __name__ == "__main__":
    folder = input("Masukkan path direktori: ")
    word = input("Masukkan kata yang ingin dicari: ")

    result, total = search_word(folder, word)

    print("\n=== HASIL PENCARIAN ===")
    for file, count in result.items():
        print(f"{os.path.basename(file)} : {count} kemunculan")

    print("\nTOTAL kemunculan kata '{}': {}".format(word, total))
