from app.services.rag_service import RAGService

rag = RAGService()

rag.ingest_documents(
    "data/documents"
)

response = rag.query(

    "What are Macros in Rust",

)

print(response["answer"])
