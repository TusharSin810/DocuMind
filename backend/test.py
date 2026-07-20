from app.services.rag_service import RAGService

rag = RAGService()

rag.ingest_documents(
    "data/documents"
)

response = rag.query(

    "What is Ownership in Rust",

)

print(response["answer"])
