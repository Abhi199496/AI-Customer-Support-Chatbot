# knowledge_base.py
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from langchain.text_splitter import CharacterTextSplitter
from langchain.docstore.document import Document

def build_knowledge_base():
    faqs = [
        Document(page_content="How do I reset my password? You can reset it via the account settings."),
        Document(page_content="What is the refund policy? Refunds are available within 30 days."),
        Document(page_content="How do I track my order? Use the tracking link in your email."),
    ]
    splitter = CharacterTextSplitter(chunk_size=200, chunk_overlap=20)
    texts = splitter.split_documents(faqs)
    embeddings = OpenAIEmbeddings()
    db = FAISS.from_documents(texts, embeddings)
    return db