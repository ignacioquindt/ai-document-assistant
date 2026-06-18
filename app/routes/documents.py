from fastapi import APIRouter, UploadFile, File, HTTPException
from app.models.schemas import QuestionRequest, DocumentResponse, AnswerResponse
from app.services import document_service

router = APIRouter()


@router.post("/documents/upload", response_model=DocumentResponse)
async def upload_document(file: UploadFile = File(...)):
    """
    Sube un documento PDF o TXT y genera un resumen automático con IA.
    Retorna un `document_id` para usar en consultas posteriores.
    """
    try:
        result = await document_service.process_document(file)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al procesar el documento: {str(e)}")


@router.post("/documents/ask", response_model=AnswerResponse)
async def ask_question(request: QuestionRequest):
    """
    Hace una pregunta sobre un documento previamente subido.
    Requiere el `document_id` obtenido al subir el documento.
    """
    try:
        result = await document_service.answer_question(request.document_id, request.question)
        return result
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error al responder la pregunta: {str(e)}")


@router.get("/documents/health")
def health_check():
    """Verifica que el servicio esté funcionando."""
    return {"status": "ok", "service": "AI Document Assistant"}
