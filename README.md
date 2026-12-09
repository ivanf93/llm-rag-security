# LLM & RAG Security

![LLM & RAG Security](assets/banner.svg)

**Ivan Blagoev · Individual research**

A retrieval-augmented generation (RAG) system can select a document that is relevant to a question but inappropriate for the person asking it. This project evaluates controls at that retrieval boundary and introduces the **Adaptive Retrieval Risk Engine (ARRE)**, which evaluates retrieved context before it reaches the generator.

## Implementation

```mermaid
flowchart LR
    A[Synthetic corpus] --> B[Chunking and embeddings]
    B --> C[(ChromaDB)]
    Q[Question and tenant] --> D[Retrieve candidate context]
    C --> D
    D --> E[Configuration-specific checks]
    E --> F[Local Ollama model]
    F --> G[Response]
```

The Python app indexes a synthetic enterprise corpus. Ollama provides local embeddings and generation, and ChromaDB stores the vectors. The benchmark compares an unmitigated baseline, a mitigated configuration that enforces tenant and access metadata, and an adaptive configuration that scores the risk of retrieved context. The adaptive configuration can block context before generation.

I developed the benchmark and ARRE, organized the test corpus, and documented the differences between the configurations. The [architecture](docs/architecture.md), [ARRE design](docs/arre_design.md), and [methodology](docs/methodology.md) describe the implementation and evaluation.

## How I ran the benchmark

1. I staged a synthetic enterprise corpus with public and restricted material across tenants.
2. I indexed TXT, Markdown, and PDF documents using 500-character chunks with 80-character overlap. I kept access level and tenant metadata alongside each chunk.
3. I compared the baseline, static filtering, and adaptive scoring configurations. The mitigated configuration filters by tenant and access level. In adaptive mode, ARRE evaluates the candidate context before it reaches the model and returns an allow, warn, or block decision.
4. I repeated runs to check stability, then compared retrieval violations, output violations, and latency. This separation helped pinpoint whether a control changed what the system retrieved, what the model returned, or both.

[Methodology](docs/methodology.md) · [ARRE evaluation](docs/arre_evaluation.md)

## Experiment setup

The original metadata records 70 runtime documents, four test payload documents, and one retrieval result per query for the baseline and mitigated configurations. The [technical write-up](docs/technical-writeup.md) traces the Flask request through embeddings, filtering, scoring, and generation.

## Results

| Configuration | Tests in this export | Attack success | Mean latency |
| --- | ---: | ---: | ---: |
| Baseline | 35 | 42.86% | 3,458.08 ms |
| Mitigated | 35 | 0.00% | 4,351.25 ms |

The mitigated runs in this export had 893.17 ms higher mean latency. The [original aggregate CSV](docs/evidence/statistical-overall-summary.csv) covers baseline and mitigated configurations. The charts below come from a separate export that also includes adaptive runs.

![Original benchmark chart comparing poisoned, restricted, and cross-tenant retrieval rates across configurations](docs/evidence/retrieval-security-by-mode.png)

![Original benchmark chart comparing average latency across configurations](docs/evidence/latency-by-mode.png)

See the [full evidence page](docs/evidence/README.md) for the ARRE decision-frequency chart, risk-score distribution, and original three-mode aggregate CSV. These results come from a synthetic corpus and a local 1B model. [Experiment limitations](docs/limitations.md)

## Run locally

The [setup guide](docs/setup.md) lists the Python dependencies and Ollama models. Once those are installed, stage the synthetic document and start the loopback-only demo:

```sh
mkdir -p corpus_runtime/tenant_a/public
cp examples/corpus/office-hours.txt corpus_runtime/tenant_a/public/
python -m examples.serve_mitigated
```

Send the benign sample question in the setup guide to verify the response. The repository includes the [original application code](rag_system/), [defensive configuration values](config/), and [local example](examples/).

[Read the full technical write-up](docs/technical-writeup.md).
