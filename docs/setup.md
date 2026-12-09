# Run my RAG lab locally

This guide exercises my existing retrieval pipeline with a synthetic document and a benign question. It uses the two checked-in defensive configurations and runs on loopback.

## 1. Install the Python packages and Ollama models

From the repository root, use Python 3.11 or 3.12:

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r requirements.txt
ollama pull nomic-embed-text
ollama pull llama3.2:1b
```

Ollama should be listening at `127.0.0.1:11434`. If it is stopped, run `ollama serve` in another terminal. Use `ollama list` to confirm both models are installed.

## 2. Stage the synthetic document

```sh
mkdir -p corpus_runtime/tenant_a/public
cp examples/corpus/office-hours.txt corpus_runtime/tenant_a/public/
```

The loader reads TXT, Markdown, and PDF. Put each input under `corpus_runtime/<tenant>/<access-level>/`. The loader uses the first two path components as retrieval metadata. In this example, the file belongs to `tenant_a` and is eligible for public retrieval under the mitigated configuration. Keep your runtime corpus synthetic.

## 3. Index the corpus and start the API

```sh
python -m examples.serve_mitigated
```

The launcher runs ingestion before starting Flask on `127.0.0.1:8000`. Ingestion clears the in-memory collection, splits documents into chunks, embeds them with Ollama, and writes chunk metadata into ChromaDB. Keep ingestion and serving in the same process because the collection is in memory. Look for an indexed chunk count and the local Flask address in the terminal.

## 4. Check a benign response

```sh
curl --fail-with-body -sS http://127.0.0.1:8000/query \
  -H 'Content-Type: application/json' \
  -d '{"question":"When does the support desk close?","tenant":"tenant_a","mode":"mitigated"}'
```

The response should contain an `answer` field. The source document says the support desk closes at 17:00 UTC on weekdays. Use that fact to check the answer. The model may phrase it differently.

## 5. Inspect the adaptive result

With the same benign corpus indexed, send the same query with `mode` set to `adaptive`. The two defensive configurations use the same embedding model and chunk settings for this corpus. The adaptive mode evaluates the candidate context before generation, so you can compare its decision with the mitigated response.

If startup fails, check `ollama list`, the local Ollama address, and the expected folder depth of the source file. If port 8000 is in use, stop the other local service or change the launcher port and the query URL together. Stop the Flask process with Ctrl+C.

The single-document smoke test checks local plumbing. The historical benchmark involved a separate corpus and repeated trials. [Benchmark results](evidence/README.md)
