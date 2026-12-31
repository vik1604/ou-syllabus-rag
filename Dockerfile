# 1. Start with a lightweight Python 3.12 image
FROM python:3.12-slim

# 2. Set the working directory inside the container
WORKDIR /app

# 3. Copy requirements first (makes future rebuilds much faster)
COPY requirements.txt .

# 4. Install Python dependencies
RUN pip install --no-cache-dir -r requirements.txt

# 5. Copy the rest of your project files (main.py, ingest.py, data/, etc.)
COPY . .

# 6. Build the ChromaDB index inside the container?
# (For v1, we can either run ingest at build or deploy—we'll handle this cleanly next!)

# 7. Expose the port FastAPI runs on
EXPOSE 8000

# 8. Start the FastAPI server (0.0.0.0 lets it accept traffic from outside the container)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]