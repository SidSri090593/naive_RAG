import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llama_index.llms.openrouter import OpenRouter
from config import CONFIG, Open_Router_API_KEY

def load_llm():
    """
    Load the OpenRouter LLM with the specified configuration.

    Returns:
        OpenRouter: An instance of the OpenRouter LLM.
    """
    print(f"Loading LLM with Model: {CONFIG['llm']['model']} and Temperature: {CONFIG['llm']['temperature']}")
    model = CONFIG["llm"]["model"]
    temperature = CONFIG["llm"]["temperature"]
    
    llm = OpenRouter(
        api_key=Open_Router_API_KEY,
        model=model,
        temperature=temperature,
        max_tokens=1024,
        api_base=CONFIG["llm"]["api_base"]
    )
    print("LLM Loaded Successfully.")
    return llm

# Testing Purpose Function
# if __name__ == "__main__":
#     print(f"API Key loaded: {Open_Router_API_KEY[:8]}...")
#     llm = load_llm()
#     response = llm.complete("What is an AI agent? Answer in one sentence.")
#     print(response)