import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_huggingface import HuggingFaceEndpointEmbeddings
from pypdf import PdfReader
import tempfile
from services.db import supabase
from uuid import uuid4
from dotenv import load_dotenv

load_dotenv()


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


def split_text(text: str, chunk_size: int = 1000, chunk_overlap: int = 200):
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )
    chunks = text_splitter.split_text(text)
    return chunks


def get_embeddings():
    """Initialize Hugging Face Embeddings Model (Free & Fast)."""
    embeddings = HuggingFaceEndpointEmbeddings(
        huggingfacehub_api_token=os.getenv("HUGGINGFACE_API_KEY"),
        model="sentence-transformers/all-MiniLM-L6-v2"
    )    
    return embeddings


def store_job_description(user_id: str, resume_id: str, job_description: str):
    supabase.table("job_descriptions").insert({
        "user_id": user_id,
        "resume_id": resume_id,
        "description": job_description
    }).execute()


def store_vector(user_id: str, resume_id: str, text_chunks: list[str], embeddings):
    vectors = embeddings.embed_documents(text_chunks)
    rows = [
        {
            "user_id": user_id,
            "resume_id": resume_id,
            "content": chunk,
            "embedding": vector,
            "metadata": {
                "user_id": user_id,
            }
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
                "user_id": user_id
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


def get_job_description(user_id: str) -> str:
    response = supabase.table("job_descriptions").select("description").eq("user_id", user_id).execute()
    if response.data and len(response.data) > 0:
        return response.data[0].get("description", "")
    return ""


def enhance_query(query: str) -> str:
    if not query or not query.strip():
        return query
    
    try:
        llm = ChatGoogleGenerativeAI(
            model="gemini-2.5-flash", 
            temperature=0.2,
            google_api_key=os.getenv("GEMINI_API_KEY")
        )
        
        enhance_prompt = f"""
        Enhance the following user question to make it clearer, more specific,
        and better structured for getting accurate answers.
        Instructions:
        - Keep the core intent of the question
        - Add necessary context if obvious
        - Make vague terms more specific
        - Ensure grammatical correctness
        - Keep it concise (don't make it unnecessarily long)
        
        Original question: {query}
        Enhanced question:"""
        
        response = llm.invoke(enhance_prompt)
        enhanced_query = response.content
        
        if enhanced_query and enhanced_query.strip():
        
            enhanced_query = enhanced_query.strip().strip('"\'')
            return enhanced_query
        else:
            return query
            
    except Exception as e:
        print(f"Error enhancing query: {e}")
        return query