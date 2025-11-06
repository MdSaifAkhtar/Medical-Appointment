import chromadb
from chromadb.config import Settings
from backend.rag.embeddings import embed_texts
import os

client = chromadb.PersistentClient(path=os.getenv("VECTOR_DB_PATH", "./data/vectordb"))

def get_or_create_collection(name="clinic_faq"):
    if name in [c.name for c in client.list_collections()]:
        return client.get_collection(name)
    return client.create_collection(name)

def upsert_docs(docs):
    col = get_or_create_collection()
    ids = [str(i) for i in range(len(docs))]
    metadatas = [{"source":"clinic_faq"} for _ in docs]
    embeddings = embed_texts(docs)
    col.upsert(ids=ids, documents=docs, metadatas=metadatas, embeddings=embeddings)
