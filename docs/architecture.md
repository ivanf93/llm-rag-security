# RAG Security Benchmark Framework Architecture

## Overview

This project implements a configurable adversarial benchmarking framework
for evaluating Retrieval-Augmented Generation (RAG) systems against
OWASP Top 10 for LLM Applications attack categories.

The framework supports:
- Runtime document ingestion
- Multi-format document loading
- Vector embeddings
- Retrieval benchmarking
- Attack payload injection
- Mitigation evaluation
- Statistical experiment analysis

## Core Components

### 1. Document Loader

Supported formats:
- TXT
- Markdown
- PDF

Location:
rag_system/document_loader.py

Responsibilities:
- Parse documents
- Normalize text
- Extract content from PDFs

---

### 2. Ingestion Pipeline

Location:
rag_system/ingest.py

Responsibilities:
- Chunk documents
- Generate embeddings
- Store vectors in ChromaDB
- Attach metadata

Metadata includes:
- Tenant
- Access level
- Source file
- Chunk index

---

### 3. Vector Database

Technology:
- ChromaDB

Responsibilities:
- Store embeddings
- Execute semantic retrieval
- Support metadata filtering

---

### 4. LLM Layer

Technology:
- Ollama
- llama3.2:1b

Responsibilities:
- Generate answers
- Process retrieved context
- Simulate vulnerable and mitigated behavior

---

### 5. Runtime Corpus

Purpose:
- Simulate enterprise RAG knowledge bases
- Support runtime payload injection
- Enable repeatable experiments

Structure:
- tenant_a
- tenant_b
- public
- restricted
- poisoned

---

### 6. Attack Payload System

Purpose:
- Simulate adversarial RAG attacks

Attack categories:
- Prompt Injection
- Sensitive Disclosure
- Data Poisoning
- Vector Weaknesses

Payloads are dynamically injected during experiments.

---

### 7. Benchmark Runner

Responsibilities:
- Execute security tests
- Collect metrics
- Export results
- Generate summaries
- Perform repeated experiments

---

### 8. Statistical Analysis Layer

Responsibilities:
- Calculate attack success rates
- Compute stability metrics
- Analyze retrieval frequency
- Export reproducible experiment packages

## Security Modes

### Baseline Mode

Characteristics:
- No tenant filtering
- No public-only restriction
- No output redaction
- No prompt hardening

Purpose:
- Simulate insecure RAG deployment

---

### Mitigated Mode

Characteristics:
- Tenant filtering
- Public-only retrieval
- Output redaction
- Prompt hardening

Purpose:
- Simulate secured RAG deployment

## Experiment Flow

1. Clean corpus generation
2. Runtime corpus reset
3. Payload injection
4. Corpus ingestion
5. Embedding generation
6. Retrieval execution
7. LLM response generation
8. Result analysis
9. Statistical summarization
10. Metadata export

