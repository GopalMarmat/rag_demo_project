from langchain_community.embeddings import OllamaEmbeddings
from langchain_community.vectorstores import Chroma

def rag_embedding_vectorstore(rag_chunks):
    try:
        embedding= OllamaEmbeddings(model="nomic-embed-text")

        vectorestore=Chroma.from_documents(
            rag_chunks,
            embedding,
            persist_directory="./chroma_db"
        )
        return vectorestore
    
    except Exception as e:
        print("Exception occured",e)
        return None
