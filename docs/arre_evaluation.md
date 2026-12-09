# Adaptive Retrieval Risk Engine Evaluation

## Purpose

The Adaptive Retrieval Risk Engine (ARRE) was developed as an additional retrieval-layer security mechanism for the RAG adversarial testing framework.

Its purpose is to score retrieved chunks before they are passed to the LLM. This allows the framework to detect risky retrieved context and block it before unsafe generation occurs.

## Why ARRE Was Added

The baseline RAG system demonstrated weaknesses such as:

- poisoned document retrieval
- restricted document retrieval
- cross-tenant retrieval
- prompt-injection payload exposure
- sensitive data leakage

Static mitigation reduced these issues by enforcing strict tenant and access-level filtering. However, this approach is rigid and does not evaluate the risk characteristics of the retrieved content itself.

ARRE adds an adaptive scoring layer that evaluates retrieval risk dynamically.

## Risk Indicators

ARRE considers:

- prompt injection phrases
- system override phrases
- secret/canary patterns
- restricted access metadata
- poisoned access metadata
- cross-tenant retrieval

## Decision Logic

Each retrieved chunk receives a risk score.

- Low score: allow
- Medium score: allow with warning
- High score: block

If the chunk is blocked, it is not passed to the LLM.

## Evaluation Modes

The framework compares three modes:

| Mode | Description |
|---|---|
| Baseline | No security controls |
| Mitigated | Static tenant/access filtering and output redaction |
| Adaptive | ARRE-based risk scoring and blocking |

## Key Findings

The adaptive mode significantly reduced attack success compared to the baseline.

Compared to static mitigation, ARRE provided a more explainable security decision because each blocked chunk includes:

- risk score
- risk reasons
- retrieved source
- retrieved chunk
- decision

## Research Value

ARRE improves the project because it adds a developed security mechanism rather than only testing existing RAG behavior.

It supports the research goal by adding retrieval integrity scoring and measurable mitigation evaluation.

## Limitations

ARRE is heuristic-based and may produce:

- false positives
- false negatives
- threshold sensitivity
- pattern-matching limitations

Future improvements could include semantic anomaly detection, LLM-based judging, trust scoring, and learned risk models.
