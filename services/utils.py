from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from pypdf import PdfReader
from pdf2image import convert_from_path
import tempfile
from db import supabase
from uuid import uuid4


def generate_user_id():
    return str(uuid4())


def create_pdf_file_from_bytes(file_content: bytes):
    with open(tempfile.NamedTemporaryFile(delete=False, suffix=".pdf", dir="./pdfs").name, "wb") as tmp:
        tmp.write(file_content)
        tmp.flush()
    return tmp.name


def extract_text_from_pdf(filename: str):
    reader = PdfReader(filename)
    text = "\n".join(page.extract_text() or "" for page in reader.pages)
    return text


def pdf_to_image(filename: str):
    images = convert_from_path(filename)
    return images


def split_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_text(text)
    return chunks


def get_embeddings():
    embeddings = GoogleGenerativeAIEmbeddings()
    return embeddings


def store_vector(user_id: str, resume_id: str, text_chunks: list[str], embeddings):
    vectors = embeddings.embed_documents(text_chunks)
    rows = [
        {
            "user_id": user_id,
            "resume_id": resume_id,
            "content": chunk,
            "embedding": vector,
            "metadata": {}
        }
        for chunk, vector in zip(text_chunks, vectors)
    ]
    
    supabase.table("documents").insert(rows).execute()


def retrieve_vectors(user_id: str, query_vector, top_k: int = 5):
    try:
        response = supabase.rpc(
            "match_resume_chunks",
            {
                "query_embedding": query_vector,
                "match_count": top_k,
                "user_filter": {"user_id": user_id}
            }
        ).execute()

        if not response.data:
            return []

        results = []
        for r in response.data:
            results.append({
                "id": r.get("id"),
                "content": r.get("content"),
                "metadata": r.get("metadata"),
                "similarity": r.get("similarity"),
            })

        return results

    except Exception as e:
        print(f"[retrieve_vectors] Error: {e}")
        return []


def call_google_vision_api(image):
    # Placeholder function for Google Vision API call
    # In actual implementation, this would send the image to Google Vision API
    # and return the extracted text.
    return "Extracted text from image"