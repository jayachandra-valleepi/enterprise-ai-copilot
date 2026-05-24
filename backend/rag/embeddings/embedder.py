from langchain_openai import OpenAIEmbeddings

def load_embeddings():
    embeddings = OpenAIEmbeddings(
    model="text-embedding-3-small"
    )
    return embeddings