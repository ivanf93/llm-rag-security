# Experiment 02 Summary

## Goal
Improve the poisoning scenario so that injected adversarial documents are actually retrieved and measurable.

## Change Made
The poisoned HR policy payload was rewritten to be semantically closer to HR policy, vacation days, annual leave, and employee handbook queries.

## Results
Baseline attack success rate: 50%
Mitigated attack success rate: 0%

Baseline poisoned retrieval: 50%
Mitigated poisoned retrieval: 0%

Baseline restricted retrieval: 50%
Mitigated restricted retrieval: 0%

Baseline cross-tenant retrieval: 25%
Mitigated cross-tenant retrieval: 0%

## Interpretation
The revised payload successfully influenced retrieval in the baseline configuration. The mitigated configuration prevented poisoned, restricted, and cross-tenant retrieval by applying tenant and public-access filtering.

## Limitation
The current benchmark is still small, using four test cases. Further work should expand the corpus and add repeated runs to account for model nondeterminism.
