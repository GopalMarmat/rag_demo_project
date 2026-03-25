from langchain_community.document_loaders import TextLoader

def rag_document(file_path):
    loader=TextLoader(file_path)
    docs=loader.load()

    return docs
