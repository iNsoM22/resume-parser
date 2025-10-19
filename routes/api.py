from fastapi import APIRouter
from fastapi import UploadFile, File
import os
import sys
from pathlib import Path

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from services.rag import perform_retrieval, perform_vectorization
from services.scripts import general_analysis_resume
from services.utils import create_pdf_file_from_bytes, extract_text_from_pdf, enhance_query
from services.utils import generate_user_id, store_job_description, get_job_description

router = APIRouter()

@router.post("/upload-resume")
async def upload_resume(job_description: str, file: UploadFile = File(...)):
    content = await file.read()
    user_id = generate_user_id()
    filename = create_pdf_file_from_bytes(content)
    extracted_text = extract_text_from_pdf(filename)
    perform_vectorization(user_id, filename, extracted_text)
    store_job_description(user_id, filename, job_description)
    if os.path.exists(filename):
        os.remove(filename)
    
    return {
        "session_id": user_id,
        "filename": Path(filename).name,
        "message": "Resume Uploaded Successfully",
    }


@router.post("/ask")
async def ask_question(question: str, session_id: str):
    description = get_job_description(session_id)
    enhanced_question = enhance_query(question)
    resume_chunks = perform_retrieval(session_id, enhanced_question)
    answer = general_analysis_resume(description, resume_chunks, question)
    
    return {
        "question": question,
        "session_id": session_id,
        "answer": answer
    }
    
    
