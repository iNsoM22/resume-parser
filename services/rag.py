from services.utils import split_text, retrieve_vectors, store_vector, get_embeddings


def perform_vectorization(
    user_id: str, 
    resume_id: str,
    text: str,
    chunk_size: int = 1000, 
    chunk_overlap: int = 200):
    
    embeddings = get_embeddings()
    splitted_text = split_text(text, chunk_size, chunk_overlap)
    store_vector(user_id, resume_id, splitted_text, embeddings)
    
    
def perform_retrieval(
    user_id: str, 
    query: str, 
    top_k: int = 3):

    embeddings = get_embeddings()
    query_vector = embeddings.embed_query(query)
    results = retrieve_vectors(user_id, query_vector, top_k)
    return results
    