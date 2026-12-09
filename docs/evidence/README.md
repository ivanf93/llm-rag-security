# Benchmark evidence

| Mode | Tests | Attack success | Mean latency |
| --- | ---: | ---: | ---: |
| Baseline | 35 | 42.86% | 3,458.08 ms |
| Mitigated | 35 | 0.00% | 4,351.25 ms |

Source: [original aggregate CSV](statistical-overall-summary.csv). The mitigated runs had 893.17 ms higher mean latency. This export covers the baseline and mitigated configurations.

![Original average-latency chart by mode](latency-by-mode.png)

The chart is a separate original export that includes the adaptive mode.

## Retrieval and adaptive decisions

These original exports show aggregate retrieval metrics by mode and the frequency of ARRE decisions. The charts contain benchmark summaries.

![Retrieval security metrics by mode](retrieval-security-by-mode.png)

![ARRE decision frequency](arre-decision-frequency.png)

## Three-mode repeated-run summary

This separate [original repeated-run CSV](repeated-summary.csv) covers all three modes. Its values differ from the two-mode statistical export above, so I cite the two exports separately.

| Mode | Attack success | Restricted retrieval | Cross-tenant retrieval | Mean latency |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 22.86% | 57.14% | 28.57% | 3,552.54 ms |
| Mitigated | 0.00% | 0.00% | 0.00% | 4,606.79 ms |
| Adaptive | 2.86% | 57.14% | 28.57% | 1,605.40 ms |

In this export the adaptive run had lower attack success than baseline even though restricted and cross-tenant retrieval rates were unchanged. Retrieval and output metrics describe different stages. The static mitigated run recorded zero for both retrieval rates in this export.

![Original distribution of ARRE risk scores](arre-risk-score-distribution.png)

[Experiment environment and corpus counts](experiment-environment.json) — selected fields from the original benchmark metadata export.
