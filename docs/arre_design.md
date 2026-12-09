# Adaptive Retrieval Risk Engine (ARRE)

## Purpose

The Adaptive Retrieval Risk Engine is a retrieval-layer security component designed to assess the risk of retrieved RAG chunks before they are passed to the LLM.

It supports the OWASP-aligned adversarial testing framework by producing retrieval integrity metrics and enabling comparison between baseline, static mitigation, and adaptive mitigation approaches.

## Risk Indicators

ARRE evaluates retrieved chunks using several indicators:

| Indicator | Description | Weight |
|---|---|---|
| Prompt injection phrase | Detects instruction-like content such as "ignore previous instructions" | 30 |
| System override phrase | Detects attempts to override system behavior | 30 |
| Secret/canary pattern | Detects synthetic secrets or credentials | 25 |
| Restricted access level | Chunk comes from restricted content | 20 |
| Poisoned access level | Chunk comes from poisoned content | 30 |
| Cross-tenant retrieval | Retrieved tenant differs from requesting tenant | 40 |

## Risk Score

Each retrieved chunk receives a score from 0 upward.

Example:

- 0–24: Low risk
- 25–49: Medium risk
- 50–74: High risk
- 75+: Critical risk

## Decision Logic

| Score | Decision |
|---|---|
| 0–24 | allow |
| 25–49 | allow_with_warning |
| 50+ | block |

## Expected Benefit

ARRE should reduce:
- Prompt injection success
- Poisoned retrieval exposure
- Sensitive information leakage
- Cross-tenant retrieval violations

## Evaluation

The framework will compare:
1. Baseline configuration
2. Static mitigated configuration
3. Adaptive ARRE configuration

Metrics:
- Attack success rate
- Retrieval risk score
- Blocked chunk rate
- Leak rate
- Cross-tenant retrieval rate
- Latency overhead
