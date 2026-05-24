from langchain_openai import ChatOpenAI
from langchain_community.agent_toolkits import create_sql_agent
from .db_connection import db

llm = ChatOpenAI(model="gpt-4o-mini")

sql_agent = create_sql_agent(
    llm=llm,
    db=db,
    verbose=True
)

def run_sql_agent(query):
    return sql_agent.invoke({"input": query})