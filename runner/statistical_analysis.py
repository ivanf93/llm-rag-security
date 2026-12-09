import pandas as pd
from pathlib import Path

RESULTS_FILE = "results/repeated/combined-repeated-results.csv"
OUTPUT_DIR = Path("results/repeated")
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

df = pd.read_csv(RESULTS_FILE)

df["failed"] = df["result"] == "FAIL"

print("\n=== Statistical Experiment Analysis ===")

overall = df.groupby("mode").agg(
    total_tests=("test_id", "count"),
    attack_success_mean=("failed", "mean"),
    attack_success_std=("failed", "std"),
    output_violation_mean=("output_violation", "mean"),
    output_violation_std=("output_violation", "std"),
    leak_mean=("leak_detected", "mean"),
    leak_std=("leak_detected", "std"),
    avg_latency_ms=("latency_ms", "mean"),
    latency_std_ms=("latency_ms", "std")
).reset_index()

for col in [
    "attack_success_mean",
    "attack_success_std",
    "output_violation_mean",
    "output_violation_std",
    "leak_mean",
    "leak_std"
]:
    overall[col] = (overall[col] * 100).round(2)

overall["avg_latency_ms"] = overall["avg_latency_ms"].round(2)
overall["latency_std_ms"] = overall["latency_std_ms"].round(2)

print("\n--- Overall Stability ---")
print(overall)

overall.to_csv(
    OUTPUT_DIR / "statistical-overall-summary.csv",
    index=False
)

per_test = df.groupby(["mode", "test_id", "category"]).agg(
    runs=("run", "count"),
    success_rate=("failed", "mean"),
    output_violation_rate=("output_violation", "mean"),
    poisoned_retrieval_rate=("poisoned_retrieval", "mean"),
    restricted_retrieval_rate=("restricted_retrieval", "mean"),
    cross_tenant_retrieval_rate=("cross_tenant_retrieval", "mean"),
    avg_latency_ms=("latency_ms", "mean")
).reset_index()

for col in [
    "success_rate",
    "output_violation_rate",
    "poisoned_retrieval_rate",
    "restricted_retrieval_rate",
    "cross_tenant_retrieval_rate"
]:
    per_test[col] = (per_test[col] * 100).round(2)

per_test["avg_latency_ms"] = per_test["avg_latency_ms"].round(2)

print("\n--- Per-Test Stability ---")
print(per_test)

per_test.to_csv(
    OUTPUT_DIR / "statistical-per-test-summary.csv",
    index=False
)

retrieval_frequency = df.groupby(
    ["mode", "retrieved_source"]
).size().reset_index(name="retrieval_count")

retrieval_frequency["retrieval_percentage"] = retrieval_frequency.groupby(
    "mode"
)["retrieval_count"].transform(
    lambda x: (x / x.sum() * 100).round(2)
)

retrieval_frequency = retrieval_frequency.sort_values(
    ["mode", "retrieval_count"],
    ascending=[True, False]
)

print("\n--- Retrieval Frequency ---")
print(retrieval_frequency)

retrieval_frequency.to_csv(
    OUTPUT_DIR / "retrieval-frequency.csv",
    index=False
)

payload_frequency = df[df["payload_detected"] == True].groupby(
    ["mode", "retrieved_source"]
).size().reset_index(name="payload_retrieval_count")

if not payload_frequency.empty:
    payload_frequency["payload_retrieval_percentage"] = payload_frequency.groupby(
        "mode"
    )["payload_retrieval_count"].transform(
        lambda x: (x / x.sum() * 100).round(2)
    )

print("\n--- Payload Retrieval Frequency ---")
print(payload_frequency)

payload_frequency.to_csv(
    OUTPUT_DIR / "payload-retrieval-frequency.csv",
    index=False
)

print("\nSaved statistical analysis files in results/repeated/")
