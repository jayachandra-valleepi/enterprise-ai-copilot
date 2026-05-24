from backend.rag.vectorstore.pinecone_store import get_vectorstore

def build_retriever():
    vectorstore = get_vectorstore("enterprise-rag")
    retriever = vectorstore.as_retriever(
    search_kwargs={"k": 4}
    )
    return retriever