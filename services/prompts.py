def fit_check_prompt(job_description: str, resume_context: str, question: str = "") -> str:
    """
    Creates a prompt to evaluate how well the resume fits the job description.
    """
    
    return f"""
    You are a professional career analyst. Your task is to evaluate how well the candidate's resume fits the given job.

    Job Description:
    {job_description}

    Resume Extracts:
    {resume_context}

    {f"Additional Question: {question}" if question else ""}

    Please provide:
    1. A detailed comparison of job requirements vs. candidate qualifications.
    2. A short summary of how well the candidate fits the job overall.
    3. Mention the most relevant skills or experiences that match the job.
    """


def missing_keywords_prompt(job_description: str, resume_context: str, question: str = "") -> str:
    """
    Creates a prompt to find missing skills, keywords, or qualifications.
    """
    
    return f"""
    You are analyzing the alignment between a job description and a candidate's resume.

    Job Description:
    {job_description}

    Resume Extracts:
    {resume_context}

    {f"Additional Question: {question}" if question else ""}

    Your task:
    1. List any important keywords, skills, or qualifications mentioned in the job description but missing in the resume.
    2. Suggest additional terms the candidate could include to improve ATS (Applicant Tracking System) visibility.
    """


def fit_score_prompt(job_description: str, resume_context: str, question: str = "") -> str:
    """
    Creates a prompt to calculate a fit score.
    """
    
    return f"""
    You are a career scoring system. Evaluate the degree of match between this job and resume.

    Job Description:
    {job_description}

    Resume Extracts:
    {resume_context}

    {f"Additional Question: {question}" if question else ""}

    Output:
    1. A percentage score from 0 to 100 representing how well the resume fits the job description.
    2. A short one-sentence justification for the score.
    """


def improvement_prompt(job_description: str, resume_context: str, question: str = "") -> str:
    """
    Creates a prompt for resume improvement suggestions.
    """
    
    return f"""
    You are a resume optimization expert. Your job is to suggest specific improvements to better align this resume with the job description.

    Job Description:
    {job_description}

    Resume Extracts:
    {resume_context}

    {f"Additional Question: {question}" if question else ""}

    Please provide:
    1. Specific improvements the candidate can make to the resume.
    2. Recommendations for phrasing or adding stronger impact.
    3. Skills or achievements that should be emphasized more.
    4. Optional formatting or structure advice.
    """


def general_analysis_prompt(job_description: str, resume_context: str, question: str = "") -> str:
    """
    Creates a general analysis prompt for the resume against the job description.
    """
    
    return f"""
    You are a career consultant. Analyze the following job description and resume extracts.

    Job Description:
    {job_description}

    Resume Extracts:
    {resume_context}

    {f"Additional Question: {question}" if question else ""}

    Provide a comprehensive analysis covering:
    1. Strengths of the resume in relation to the job.
    2. Areas for improvement.
    3. Overall suitability of the candidate for the role.
    """