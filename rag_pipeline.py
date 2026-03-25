from ollama_llm import llm

def rag_pipeline(query,context):
    prompt=f"""
    Answer the question properly using below context.
    context: {context}
    Question: {query}
    """
    rag_response=llm(prompt)

    return rag_response
