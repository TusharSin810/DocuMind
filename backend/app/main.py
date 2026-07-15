from fastapi import FastAPI

app = FastAPI(
    title="DocuMind API",
    version="1.0.0",
    description="AI Documentation Assistant powered by RAG"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to DocuMind!",
        "status": "Running"
    }