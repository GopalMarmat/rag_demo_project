from langchain_text_splitters import RecursiveCharacterTextSplitter

def rag_chunk(docs):

    chunks_splitter=RecursiveCharacterTextSplitter(
        chunk_size=300,
        chunk_overlap=50
    )

    rag_splits=chunks_splitter.split_documents(docs)

    return rag_splits