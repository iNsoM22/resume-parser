
from services.rag import perform_retrieval


def retrieve_relevant_chunks(user_id: str, question: str):
    """
    Retrieve relevant chunks for the given question.
    """
    return perform_retrieval(user_id, question)
