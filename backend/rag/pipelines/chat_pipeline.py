from langchain_openai import ChatOpenAI
from langchain.chains.conversational_retrieval.base import ConversationalRetrievalChain
from backend.rag.retriever.retriever import build_retriever
from backend.services.memory_service import load_memory


llm = ChatOpenAI(
model="gpt-4o-mini",
temperature=0
)


qa_chain = ConversationalRetrievalChain.from_llm(
llm=llm,
retriever=build_retriever(),
memory=load_memory()
)
def ask_question(query):
    response = qa_chain.invoke({"question": query})
    return response["answer"]