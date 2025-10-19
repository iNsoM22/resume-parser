from langchain_google_genai.embeddings import GoogleGenerativeAIEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from utils import split_text, retrieve_vectors, store_vector, get_embeddings


def perform_vectorization(
    user_id: str, 
    resume_id: str,
    text: str,
    embeddings: GoogleGenerativeAIEmbeddings,
    chunk_size: int = 1000, 
    chunk_overlap: int = 200):

    splitted_text = split_text(text, chunk_size, chunk_overlap)
    store_vector(user_id, resume_id, splitted_text, embeddings)
    
    
def perform_retrieval(
    user_id: str, 
    resume_id: str,
    query: str, 
    embeddings: GoogleGenerativeAIEmbeddings,
    top_k: int = 5):

    results = retrieve_vectors(user_id, resume_id, query, embeddings, top_k)
    return results
    