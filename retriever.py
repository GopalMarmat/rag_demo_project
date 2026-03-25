
def rag_retriever(query,vectorestore):

    retriver=vectorestore.as_retriever(
        search_type="mmr",
        search_kwargs={
            "k":3,
            "fetch_k":10
        }
    )

    retrive_results=retriver.invoke(query)
    context= "\n".join([doc.page_content for doc in retrive_results])
    return context

