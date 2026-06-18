import os
import uuid
from groq import Groq
from fastapi import UploadFile, HTTPException
import PyPDF2
import io

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

document_store: dict[str, str] = {}


def _extract_text_from_pdf(file_bytes: bytes) -> str:
    reader = PyPDF2.PdfReader(io.BytesIO(file_bytes))
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    if not text.strip():
        raise HTTPException(status_code=400, detail="No se pudo extraer texto del PDF.")
    return text


def _extract_text_from_txt(file_bytes: bytes) -> str:
    try:
        return file_bytes.decode("utf-8")
    except UnicodeDecodeError:
        return file_bytes.decode("latin-1")


async def process_document(file: UploadFile) -> dict:
    filename = file.filename or "documento"
    extension = filename.rsplit(".", 1)[-1].lower() if "." in filename else ""

    if extension not in ("pdf", "txt"):
        raise HTTPException(status_code=400, detail="Solo se aceptan PDF o TXT.")

    file_bytes = await file.read()
    text = _extract_text_from_pdf(file_bytes) if extension == "pdf" else _extract_text_from_txt(file_bytes)
    text_truncated = text[:15000]

    prompt = (
        "Eres un asistente experto en análisis de documentos. "
        "Resume el siguiente documento en español de forma clara y concisa, "
        "destacando los puntos más importantes en no más de 5 párrafos:\n\n"
        f"{text_truncated}"
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
    )

    doc_id = str(uuid.uuid4())
    document_store[doc_id] = text

    return {
        "document_id": doc_id,
        "filename": filename,
        "summary": response.choices[0].message.content,
        "char_count": len(text),
        "message": "Documento procesado exitosamente.",
    }


async def answer_question(document_id: str, question: str) -> dict:
    text = document_store.get(document_id)
    if not text:
        raise HTTPException(status_code=404, detail="Documento no encontrado.")

    prompt = (
        "Eres un asistente experto en análisis de documentos. "
        "Responde en español basándote únicamente en el contenido del documento. "
        "Si la respuesta no está en el documento, indicalo.\n\n"
        f"DOCUMENTO:\n{text[:15000]}\n\n"
        f"PREGUNTA: {question}"
    )

    response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
        messages=[{"role": "user", "content": prompt}],
        max_tokens=1024,
    )

    return {
        "document_id": document_id,
        "question": question,
        "answer": response.choices[0].message.content,
    }