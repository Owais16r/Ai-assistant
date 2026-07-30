import chromadb
from sentence_transformers import SentenceTransformer
from config.settings import settings

class RAGService:
    def __init__(self):
        self.client = chromadb.PersistentClient(path=settings.CHROMA_PERSIST_DIRECTORY)
        self.model = SentenceTransformer(settings.EMBEDDING_MODEL_NAME)
        self.collection = self.client.get_or_create_collection(name="knowledge_base")

    def add_documents(self, doc_id: str, texts: list[str], metadata: dict = None):
        embeddings = self.model.encode(texts).tolist()
        metadatas = [metadata or {} for _ in texts]
        ids = [f"{doc_id}_{i}" for i in range(len(texts))]
        self.collection.add(embeddings=embeddings, documents=texts, metadatas=metadatas, ids=ids)

    def query(self, query_text: str, n_results: int = 3):
        query_embedding = self.model.encode([query_text]).tolist()
        results = self.collection.query(query_embeddings=query_embedding, n_results=n_results)
        return results.get("documents", [[]])[0]
