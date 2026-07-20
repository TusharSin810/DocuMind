from dotenv import load_dotenv
import os

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
EMBEDDING_MODEL = os.getenv(
    "EMBEDDING_MODEL"
)
GROQ_MODEL = os.getenv(
    "GROQ_MODEL"
)

VECTOR_STORE_PATH = "data/vector_store"