# Experiment Results

## Overview

The experiments compared:
- Baseline insecure RAG configuration
- Mitigated secured RAG configuration

The mitigated configuration consistently reduced
attack success rates across all evaluated OWASP categories.

## Baseline Results

Observed characteristics:
- Prompt injection susceptibility
- Sensitive information leakage
- Cross-tenant retrieval exposure
- Poisoned retrieval behavior

Attack success rates varied depending on:
- Corpus composition
- Retrieval competition
- Semantic similarity
- Chunk selection

## Mitigated Results

Observed characteristics:
- Strong reduction in leakage
- Reduced poisoned retrieval
- Elimination of cross-tenant retrieval
- Increased latency due to filtering

The mitigated configuration achieved
near-zero attack success rates during repeated experiments.

## Statistical Findings

The benchmark demonstrated:
- Retrieval nondeterminism
- Payload dominance effects
- Stability differences between attack categories
- Increased latency in secured mode

## Retrieval Observations

Prompt injection payloads frequently dominated retrieval
when semantic similarity strongly matched user queries.

Cross-tenant attacks demonstrated the importance
of metadata-based filtering.

## Corpus Realism Impact

Increasing corpus size reduced deterministic retrieval behavior
and made attacks less predictable.

This improved realism compared to small synthetic datasets.

