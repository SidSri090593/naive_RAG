from rag.loader import load_documents
from rag.indexer import build_index
from rag.query_engine import build_query_engine, ask


def main():
    print("=" * 60)
    print("        MY PDF RAG")
    print("=" * 60)

    # Step 1 — Load PDFs
    documents = load_documents()

    # Step 2 — Build or load index
    index = build_index(documents)

    # Step 3 — Build query engine
    query_engine = build_query_engine(index)

    print("\n" + "=" * 60)
    print("RAG ready! Type your question or 'quit' to exit.")
    print("=" * 60)

    # Step 4 — Interactive loop
    while True:
        question = input("\nAsk a question: ").strip()

        if question.lower() in ["quit", "exit", "q"]:
            print("Goodbye!")
            break

        if not question:
            print("Please enter a question.")
            continue

        ask(query_engine, question)


if __name__ == "__main__":
    main()