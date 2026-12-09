# Limitations

## Small-Scale Environment

The framework uses a local experimental environment
rather than a production enterprise deployment.

## Limited Model Size

The experiments use:
- llama3.2:1b

Larger models may behave differently.

## Synthetic Dataset

Although the corpus simulates enterprise data,
it is still partially synthetic.

## Limited OWASP Coverage

Not all OWASP LLM categories were implemented.

Examples not fully covered:
- Excessive agency
- Tool abuse
- Autonomous agents
- Plugin exploitation

## Simplified Mitigations

Mitigations are simplified compared to enterprise systems.

Advanced defenses such as:
- anomaly detection
- semantic filtering
- trust scoring
- LLM judges

were not fully implemented.

## Local Deployment Constraints

The framework was optimized for limited hardware resources:
- Local VM
- CPU-only inference
- Lightweight embeddings

## Non-Deterministic Behavior

LLM responses may vary between runs,
which can affect attack consistency.

Repeated experiments were used to reduce this effect.

