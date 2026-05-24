from langchain.text_splitter import RecursiveCharacterTextSplitter
def text_splitter():
    splitter = RecursiveCharacterTextSplitter(
    chunk_size=1000,
    chunk_overlap=200
    )
    return splitter