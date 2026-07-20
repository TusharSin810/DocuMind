from app.services.document_loader import DocumentLoader
from app.services.text_splitter import TextChunker
from app.services.embeddings import EmbeddingService
from app.services.vector_store import VectorStore
from app.services.prompt_builder import PromptBuilder
from app.services.llm import LLMService
from app.core.config import VECTOR_STORE_PATH


class RAGService:

    def __init__(self):

        self.loader = DocumentLoader()

        self.chunker = TextChunker()

        self.embedder = EmbeddingService()

        self.llm = LLMService()

        sample = self.embedder.embed_query("Hello")

        dimension = len(sample)

        self.vector_store = VectorStore(
            dimension=dimension
        )
    
    def ingest_documents(self, dir_path):

        documents = self.loader.load_directory(dir_path)

        chunks = self.chunker.split_documents(
        documents
        )

        texts = [
        chunk.page_content
        for chunk in chunks
        ]

        embeddings = self.embedder.embed_documents(
        texts
        )

        self.vector_store.add_documents(
        embeddings,
        chunks
        )

        self.vector_store.save(
        VECTOR_STORE_PATH
        )

        return len(chunks)


    def query(self, question, k=4):

        query_embedding = self.embedder.embed_query(
        question
        )

        docs = self.vector_store.search(
        query_embedding,
        k=k
        )

        context = "\n\n".join(

        doc.page_content

        for doc in docs

        )

        prompt = PromptBuilder.build(
        context,
        question
        )

        answer = self.llm.generate(
        prompt
        )

        return {

        "answer": answer,

        "sources": [
            doc.metadata
            for doc in docs
        ]}
    
        