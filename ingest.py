import os
from pypdf import PdfReader
from dotenv import load_dotenv
from google import genai
import chromadb

load_dotenv()
client_ai = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))

# 1. Extract text from syllabus PDF
reader = PdfReader("data/syllabus.pdf")
full_text = "\n".join(page.extract_text() or "" for page in reader.pages)

# 2. Simple overlapping chunking (we'll upgrade to structure-aware chunks in v2)
CHUNK_SIZE = 1000
OVERLAP = 150
chunks = []
start = 0
while start < len(full_text):
    chunks.append(full_text[start : start + CHUNK_SIZE])
    start += CHUNK_SIZE - OVERLAP

print(f"Created {len(chunks)} chunks. Embedding...")

# 3. Store in local ChromaDB
db = chromadb.PersistentClient(path="./chroma_db")
collection = db.get_or_create_collection(name="ou_syllabus")

for i, chunk in enumerate(chunks):
    emb = client_ai.models.embed_content(
        model="gemini-embedding-001",
        contents=chunk,
    ).embeddings[0].values

    collection.upsert(
        ids=[f"chunk_{i}"],
        embeddings=[emb],
        documents=[chunk],
    )

print("Done! Syllabus indexed in ./chroma_db")