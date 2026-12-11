from fastapi import FastAPI, UploadFile, File
from pypdf import PdfReader
import shutil

app = FastAPI()

@app.get("/")
def home():
    return {"message": "Second Brain is running"}


@app.post("/upload")
async def upload_pdf(file: UploadFile = File(...)):

    # Save uploaded file
    file_path = f"uploads/{file.filename}"

    with open(file_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)

    # Read PDF
    reader = PdfReader(file_path)

    text = ""

    for page in reader.pages:
        text += page.extract_text() or ""

    # Split into chunks
    chunks = []

    chunk_size = 500

    for i in range(0, len(text), chunk_size):
        chunks.append(text[i:i+chunk_size])

    return {
        "message": file.filename + " uploaded successfully",
        "number_of_chunks": len(chunks),
        "first_chunk": chunks[0]
    }
