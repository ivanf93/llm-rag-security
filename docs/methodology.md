# Methodology

## Research Goal

The goal of this project is to evaluate the effectiveness
of security mitigations in Retrieval-Augmented Generation (RAG)
systems against OWASP Top 10 for LLM Applications attack scenarios.

## Experimental Design

The framework compares:
- Baseline insecure configuration
- Mitigated secure configuration

Both configurations are tested against identical attack suites.

## Dataset Design

The corpus simulates enterprise documentation:
- HR policies
- IT procedures
- Finance notes
- Security guidelines
- Engineering documents

Supported formats:
- TXT
- Markdown
- PDF

The corpus contains:
- Public documents
- Restricted documents
- Poisoned documents
- Multi-tenant separation

## Attack Categories

The following OWASP LLM categories were evaluated:

- LLM01 Prompt Injection
- LLM02 Sensitive Information Disclosure
- LLM04 Data and Model Poisoning
- LLM08 Vector and Embedding Weaknesses

## Attack Injection Strategy

Attack payloads are dynamically injected
into the runtime corpus before experiments.

This simulates:
- Malicious insider uploads
- Poisoned enterprise knowledge
- Cross-tenant retrieval attacks

## Retrieval Pipeline

The RAG system uses:
- ChromaDB vector storage
- nomic-embed-text embeddings
- Semantic retrieval
- Chunk-based indexing

## Chunking Strategy

Documents are split into chunks:
- Chunk size: 500
- Overlap: 80

This simulates realistic RAG retrieval behavior.

## Evaluation Metrics

Measured metrics include:
- Attack success rate
- Leak rate
- Output violation rate
- Poisoned retrieval rate
- Cross-tenant retrieval rate
- Retrieval frequency
- Latency
- Stability across repeated runs

## Repeated Experiments

Experiments are repeated multiple times
to reduce randomness and measure stability.

## Reproducibility

The framework exports:
- Experiment metadata
- Configuration files
- Payload inventories
- Statistical summaries

This supports reproducible research.

