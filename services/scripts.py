from services.llm import ask_llm, get_resume_assistant
from services.prompts import (fit_check_prompt, 
                              fit_score_prompt, general_analysis_prompt, 
                              improvement_prompt, 
                              missing_keywords_prompt)


def analyze_resume(job_desc, resume_chunks, query):
    context = "\n\n".join(chunk["content"] for chunk in resume_chunks)
    prompt = fit_check_prompt(job_desc, context, query)
    llm = get_resume_assistant()
    return ask_llm(llm, prompt)


def missing_keywords_resume(job_desc, resume_chunks, query):
    context = "\n\n".join(chunk["content"] for chunk in resume_chunks)
    prompt = missing_keywords_prompt(job_desc, context, query)
    llm = get_resume_assistant()
    return ask_llm(llm, prompt)


def fit_score_resume(job_desc, resume_chunks, query):
    context = "\n\n".join(chunk["content"] for chunk in resume_chunks)
    prompt = fit_score_prompt(job_desc, context, query)
    llm = get_resume_assistant()
    return ask_llm(llm, prompt)


def improve_resume(job_desc, resume_chunks, query):
    context = "\n\n".join(chunk["content"] for chunk in resume_chunks)
    prompt = improvement_prompt(job_desc, context, query)
    llm = get_resume_assistant()
    return ask_llm(llm, prompt)


def general_analysis_resume(job_desc, resume_chunks, query):
    context = "\n\n".join(chunk["content"] for chunk in resume_chunks)
    prompt = general_analysis_prompt(job_desc, context, query)
    llm = get_resume_assistant()
    return ask_llm(llm, prompt)