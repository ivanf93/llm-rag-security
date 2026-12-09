"""Index the synthetic corpus and serve the mitigated example on loopback."""

from rag_system.ingest import ingest_corpus


def main():
    ingest_corpus("mitigated")
    from rag_system.app import app

    app.run(host="127.0.0.1", port=8000, debug=False)


if __name__ == "__main__":
    main()
