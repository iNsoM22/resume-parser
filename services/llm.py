import os
from langchain_google_genai import ChatGoogleGenerativeAI


def get_resume_assistant():
    """
    Initializes and returns a configured Gemini LLM instance
    with system-level instructions for consistent behavior.
    """

    system_instruction = (
        "You are a professional AI career assistant.\n"
        "Your role is to:\n"
        "1. Analyze resumes and job descriptions carefully.\n"
        "2. Identify how well the candidate fits the job.\n"
        "3. Highlight matching skills, relevant experience, and achievements.\n"
        "4. Point out gaps or missing requirements honestly but constructively.\n"
        "5. Suggest improvements in clear, actionable terms.\n\n"
        "When answering questions:\n"
        "- Use only the information retrieved from the resume context.\n"
        "- Be factual and concise, avoiding assumptions.\n"
        "- Provide structured, professional feedback.\n"
    )

    llm = ChatGoogleGenerativeAI(
        model="gemini-2.5-flash",
        temperature=0.2,
        system_instruction=system_instruction,
        google_api_key=os.getenv("GEMINI_API_KEY")
    )

    return llm


def ask_llm(llm, prompt):
    """
    Sends a prompt to the provided LLM instance and returns the response.
    """
    response = llm.invoke(prompt)
    return response.content