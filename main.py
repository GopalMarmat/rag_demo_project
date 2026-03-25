from load_documents import rag_document
from chunk_documents import rag_chunk
from create_embeddings_vectoredb import rag_embedding_vectorstore
from retriever import rag_retriever
from rag_pipeline import rag_pipeline


def main(query):
    file_path="rag_data.txt"
    #document Loading
    docs=rag_document(file_path=file_path)
    #Chunking
    rag_chunks=rag_chunk(docs=docs)
    # Embedding and Vectore Store
    vectorestore=rag_embedding_vectorstore(rag_chunks=rag_chunks)
    #Retriver
    rag_context=rag_retriever(query=query,vectorestore=vectorestore)
    # Rag_Pipeline or Structre output from LLM
    rag_response=rag_pipeline(query=query, context=rag_context)
    print(rag_response)
    return True

main("What is Salesforce")
