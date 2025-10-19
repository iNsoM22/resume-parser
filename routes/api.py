from fastapi import APIRouter
from fastapi import UploadFile, File
from services.utils import create_pdf_file_from_bytes
from services.utils import generate_user_id
from pathlib import Path

router = APIRouter()

@router.post("/upload-resume")
async def upload_resume(file: UploadFile = File(...)):
    content = await file.read()
    user_id = generate_user_id()
    filename = create_pdf_file_from_bytes(content)
    return {
        "session_id": user_id,
        "filename": Path(filename).name,
        "message": "Resume uploaded successfully",
    }


@router.post("/ask")
async def ask_question(question: str, session_id: str):
    # Placeholder for handling the question with the given session_id
    return {
        "question": question,
        "session_id": session_id,
        "answer": "This is a placeholder answer."
    }