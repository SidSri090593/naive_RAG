import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llama_index.embeddings.openai import OpenAIEmbedding
from config import CONFIG, Open_Router_API_KEY

def load_embeddings():
    """
    Load the OpenAI Embeddings with the specified configuration.

    Returns:
        OpenAIEmbedding: An instance of the OpenAI Embeddings.
    """
    print(f"Loading Embeddings with Model: {CONFIG['embeddings']['model']}")
    model = CONFIG["embeddings"]["model"]
    api_base = CONFIG["embeddings"]["api_base"]
    embed_model = OpenAIEmbedding(
        api_key=Open_Router_API_KEY,
        model=model,
        api_base=api_base
    )
    print("Embeddings Loaded Successfully.")
    return embed_model

# Testing Purpose Function
# if __name__ == "__main__":
#     embed_model = load_embeddings()

#     test_text = "AI agents are autonomous systems that perceive and act."
#     embedding = embed_model.get_text_embedding(test_text)

#     print(f"Embedding dimensions: {len(embedding)}")
#     print(f"First 5 values:       {embedding[:5]}")
#     # Print the whole embedding Vector
#     print(f"Full Embedding Vector: {embedding}")