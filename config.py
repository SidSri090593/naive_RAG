import os
from dotenv import load_dotenv

load_dotenv()
Open_Router_API_KEY = os.getenv("OPENROUTER_API_KEY")

CONFIG = {
    "llm": {
        "model": "openai/gpt-4o-mini",
        "temperature": 0.1,
        "api_base": "https://openrouter.ai/api/v1"
    },
    "embeddings": {
        "model": "text-embedding-3-small",                  # ← add openai/ prefix
        "api_base": "https://openrouter.ai/api/v1",         # ← add this
        "chunk_size": 500,
        "chunk_overlap": 50
    },
    "index" : {
        "storage_path": "storage"                           # Path to Store the Storage
    },
    "paper" : {
        "folder" : "papers"                                 # Folder to Load the Papers from
    },
    "retriever" : {
        "similarity_top_k": 5                               # Number of Top Documents to Retrieve
    }
}