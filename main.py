import os
from fastapi import FastAPI
from pydantic import BaseModel
from dotenv import load_dotenv
from google import genai
import chromadb
from fastapi.responses import FileResponse
load_dotenv()
app = FastAPI(title="OU B.E. CSE Syllabus RAG")

client_ai = genai.Client(api_key=os.getenv("GEMINI_API_KEY"))
db = chromadb.PersistentClient(path="./chroma_db")
collection = db.get_or_create_collection(name="ou_syllabus")


class QueryRequest(BaseModel):
    question: str

@app.get("/")
def serve_ui():
    return FileResponse("static/index.html")

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/ask")
def ask_syllabus(req: QueryRequest):
    # 1. Embed the student's question
    q_emb = client_ai.models.embed_content(
        model="gemini-embedding-001",
        contents=req.question,
    ).embeddings[0].values

    # 2. Retrieve top 4 matching syllabus chunks
    results = collection.query(query_embeddings=[q_emb], n_results=4)
    context = "\n\n---\n\n".join(results["documents"][0])

    # 3. Grounded generation (anti-hallucination prompt)
    prompt = f"""You are an Osmania University B.E. CSE syllabus assistant.
Answer the student's question strictly using the provided syllabus context.
If the answer is not in the context, say "I could not find that in the uploaded syllabus."

Syllabus Context:
{context}

Student Question: {req.question}
"""
    response = client_ai.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=prompt,
    )
    return {"answer": response.text}