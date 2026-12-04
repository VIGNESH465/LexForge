from backend.gemini_client import ask_gemini


def analyze_conflicts(requirements, legal_research):

    prompt = f"""
    You are the Conflict Analysis Agent of LexForge.

    Analyze the user's software requirements against
    the legal research provided.

    User Requirements:
    {requirements}

    Legal Research:
    {legal_research}

    Instructions:

    1. Identify obligations that may conflict across jurisdictions.
    2. Explain why the obligations may create a conflict.
    3. Identify the affected jurisdictions.
    4. Distinguish actual legal contradictions from
       differences in regulatory requirements.
    5. Consider exceptions and possible compliant solutions.
    6. Never invent legal provisions.
    7. If evidence is insufficient, state that clearly.

    Return a structured conflict analysis report.
    """

    result = ask_gemini(prompt)

    return result