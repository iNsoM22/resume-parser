
from services.rag import perform_retrieval, perform_vectorization
from utils import extract_text_from_pdf, pdf_to_image, call_google_vision_api, split_text

def get_pdf_text(file_path: str) -> str:
    """
    Identify if PDF is text-based or image-based and extract text accordingly.
    """
    
    text = extract_text_from_pdf(file_path)
    if text.strip():
        return text
    else:
        # Image-based PDF
        images = pdf_to_image(file_path)
        extracted_text = ""
        for image in images:
            extracted_text += call_google_vision_api(image)
        return extracted_text


def vectorize_resume(user_id: str, resume_id: str, file_path: str, embeddings):
    """
    Vectorize the resume and store vectors in the database.
    """
    return perform_vectorization(user_id, resume_id, file_path, embeddings)


def retrieve_relevant_chunks(user_id: str, resume_id: str, question: str, embeddings):
    """
    Retrieve relevant chunks for the given question.
    """
    return perform_retrieval(user_id, resume_id, question, embeddings)


def enhanced_answer_tool(question: str) -> str:
    from langchain_google_genai import ChatGoogleGenerativeAI
    llm = ChatGoogleGenerativeAI(model="gemini-1.5-flash", temperature=0.3)
    enhance_prompt = f"Enhance the following user question to make it clearer and more specific:\n\n{question}"
    enhanced_q = llm.invoke(enhance_prompt).content
    return enhanced_q or ""