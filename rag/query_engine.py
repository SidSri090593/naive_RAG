import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from llama_index.core import VectorStoreIndex
from llama_index.core.retrievers import VectorIndexRetriever
from llama_index.core.query_engine import RetrieverQueryEngine
from config import CONFIG

def build_query_engine(index: VectorStoreIndex) -> RetrieverQueryEngine:
    print("Building query engine...")

    retriever = VectorIndexRetriever(
        index=index,
        similarity_top_k=CONFIG['retriever']['similarity_top_k'],
        include_metadata=True,
    )
    query_engine = RetrieverQueryEngine(retriever=retriever)
    print("Query engine built successfully.")
    return query_engine

def ask(query_engine: RetrieverQueryEngine, question: str) -> str:
    print(f"Processing question: {question}")
    print("-" * 60)
    response = query_engine.query(question)
    print(f"Answer:\n{response.response}")
    for i, node in enumerate(response.source_nodes):
        print(f"  [{i+1}] {node.metadata.get('file_name', 'unknown')} "
              f"— page {node.metadata.get('page_label', '?')} "
              f"(score: {round(node.score, 3)})")
    return response

# if __name__ == "__main__":
#     from rag.loader import load_documents
#     from rag.indexer import build_index

#     documents = load_documents()
#     index = build_index(documents)
#     query_engine = build_query_engine(index)

#     ask(query_engine, "What are the main types of AI agents?")
#     ask(query_engine, "What are the key challenges in building autonomous agents?")