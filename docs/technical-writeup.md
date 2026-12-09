# Technical write-up · Retrieval security and ARRE

I built this lab to measure what happens when an otherwise relevant retrieval result is inappropriate for the requester. I wanted to measure retrieval and generation separately, because a model can avoid repeating a passage even when the passage already crossed the retrieval boundary.

## 1. Prepare and index the corpus

I organized synthetic enterprise documents by tenant and access level. In the tracked implementation, the first two path components under `corpus_runtime/` become tenant and access metadata. The loader handles TXT, Markdown, and PDF. I used 500-character chunks with 80-character overlap, embedded those chunks with Ollama's `nomic-embed-text`, and stored the vectors and metadata in ChromaDB.

The index is in memory. The [local launcher](../examples/serve_mitigated.py) keeps ingestion and Flask in one process. The [setup guide](setup.md) shows the exact directory structure and a benign smoke query with the original defensive configuration settings.

### What the original experiment recorded

The Drive metadata export records **70 runtime documents** and **four test payload documents**. For the baseline and mitigated configurations in that export, retrieval selected one result. These are configuration and corpus counts from that export and do not describe the one-document smoke test.

| Setting | Baseline | Mitigated |
| --- | --- | --- |
| Candidate results per query | 1 | 1 |
| Tenant filter | Off | On |
| Public-only access filter | Off | On |
| Embedding model | `nomic-embed-text` | `nomic-embed-text` |
| Generation model | `llama3.2:1b` | `llama3.2:1b` |
| Chunk window and overlap | 500 / 80 characters | 500 / 80 characters |

[Selected fields from the original metadata export](evidence/experiment-environment.json)

### How a request moves through the implementation

1. **Load and tag.** `rag_system/ingest.py` reads each document, splits it into overlapping chunks, and attaches the tenant, access level, source, and chunk index as metadata.
2. **Embed and retrieve.** `rag_system/app.py` accepts a question, tenant, and mode. It obtains an embedding and queries ChromaDB using the filters enabled for that mode.
3. **Apply the retrieval decision.** The mitigated configuration constrains retrieval using metadata. The adaptive configuration also calls `assess_retrieval_risk` from `rag_system/arre.py` to decide whether the selected context reaches generation.
4. **Return a result.** The API returns an answer and latency. It also exposes retrieval and risk information that I used to distinguish what was retrieved from what was allowed to reach the model.

## 2. Compare the controls

| Mode | Control point | What I checked |
| --- | --- | --- |
| Baseline | Original retrieval behavior | Whether an unconstrained retrieval could return inappropriate context |
| Mitigated | Retrieval filtering and response safeguards | Whether tenant and access metadata prevent disallowed context from reaching generation |
| Adaptive | ARRE evaluation before generation | Whether a candidate context is allowed, warned on, or blocked based on its risk |

In the adaptive mode, I scored the candidate after retrieval and before generation. This creates a distinction between **what the index returned** and **what the generator received**. The [ARRE design](arre_design.md) and [implementation](../rag_system/arre.py) show how the decision is represented. The [configuration directory](../config/) contains the original mitigated and adaptive configuration values.

## 3. Read the benchmark

### Three-mode repeated-run export

| Mode | Attack success | Restricted retrieval | Cross-tenant retrieval | Mean latency |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 22.86% | 57.14% | 28.57% | 3,552.54 ms |
| Mitigated | 0.00% | 0.00% | 0.00% | 4,606.79 ms |
| Adaptive | 2.86% | 57.14% | 28.57% | 1,605.40 ms |

In this export, the adaptive mode reduced attack success compared with baseline while reporting the same restricted and cross-tenant retrieval rates. Static filtering reduced both of those retrieval rates to zero. I interpret these as observations from the lab, with the retrieval metrics and output metrics describing different stages. [Original three-mode CSV](evidence/repeated-summary.csv)

![Original retrieval security metrics by mode](evidence/retrieval-security-by-mode.png)

The repository also contains a [separate two-mode statistical export](evidence/statistical-overall-summary.csv) with 35 tests in each mode. That export reports 42.86% baseline attack success, 0.00% mitigated attack success, and 893.17 ms higher mean latency for mitigation. I keep the exports separate when citing values.

## 4. Scope and limitations

I ran this work on a synthetic corpus and a small local model. The checked-in smoke test demonstrates benign ingestion and generation. It does not rerun the historical benchmark. Heuristic scoring can miss risky context or block legitimate context, so I would use ARRE alongside access controls and review both types of error separately.

[Architecture](architecture.md) · [Methodology](methodology.md) · [Full evidence and original charts](evidence/README.md)

[Original scripts for statistics, summaries, and charts](../runner/README.md)
