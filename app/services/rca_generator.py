from app.core.llm import call_llm

def generate_rca(results):
    prompt = f"""
    Analyze the following:

    {results}

    Provide:
    - Root Cause
    - Fix Suggestion
    """

    return call_llm(prompt)