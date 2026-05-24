from langchain_pinecone import PineconeVectorStore
from backend.rag.embeddings.embedder import load_embeddings
import os
from dotenv import load_dotenv

load_dotenv()

INDEX_NAME = os.getenv("INDEX_NAME")


def get_vectorstore(index_name):  
    vectorstore = PineconeVectorStore(
    index_name=INDEX_NAME,
    embedding=load_embeddings()
    )
    return vectorstore