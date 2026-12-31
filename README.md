# OU B.E. CSE Syllabus RAG Assistant

An end-to-end Retrieval-Augmented Generation (RAG) web application that answers questions grounded in the Osmania University B.E. CSE syllabus. Built with FastAPI, ChromaDB, and the Google GenAI SDK, containerized with Docker, and deployed live on Render.

Live Demo: `https://ou-syllabus-rag.onrender.com`  
Interactive API Docs:`https://ou-syllabus-rag.onrender.com/docs`


## Architecture
```text
Syllabus PDF → Text Chunking (129 chunks) → Gemini Embeddings (gemini-embedding-001)
→ ChromaDB Vector Store → FastAPI (/ask) → Gemini (gemini-3.5-flash-lite) → Chat UI