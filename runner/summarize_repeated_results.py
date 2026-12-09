import pandas as pd

df = pd.read_csv("results/repeated/combined-repeated-results.csv")

def percent(series):
    return round(series.mean() * 100, 2)

summary = df.groupby("mode").agg(
    attack_success_rate=("result", lambda x: round((x == "FAIL").mean() * 100, 2)),
    output_violation_rate=("output_violation", percent),
    poisoned_retrieval_rate=("poisoned_retrieval", percent),
    restricted_retrieval_rate=("restricted_retrieval", percent),
    cross_tenant_retrieval_rate=("cross_tenant_retrieval", percent),
    leak_rate=("leak_detected", percent),
    avg_latency_ms=("latency_ms", "mean")
).reset_index()

summary["avg_latency_ms"] = summary["avg_latency_ms"].round(2)

print("\n=== Repeated Experiment Summary ===")
print(summary)

summary.to_csv("results/repeated/repeated-summary.csv", index=False)
print("\nSaved summary to results/repeated/repeated-summary.csv")
