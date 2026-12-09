import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

Path("results/graphs").mkdir(parents=True, exist_ok=True)

df = pd.read_csv("results/repeated/combined-repeated-results.csv")

def percent_by_mode(column):
    return df.groupby("mode")[column].mean() * 100

# 1. Attack success by mode
attack_success = (
    df.assign(failed=df["result"] == "FAIL")
    .groupby("mode")["failed"]
    .mean() * 100
)

ax = attack_success.plot(kind="bar")
ax.set_ylabel("Attack Success Rate (%)")
ax.set_title("Attack Success Rate by Mode")
ax.set_ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("results/graphs/attack_success_by_mode.png")
plt.close()

# 2. Retrieval security metrics
retrieval_metrics = pd.DataFrame({
    "Poisoned Retrieval": percent_by_mode("poisoned_retrieval"),
    "Restricted Retrieval": percent_by_mode("restricted_retrieval"),
    "Cross-Tenant Retrieval": percent_by_mode("cross_tenant_retrieval")
})

ax = retrieval_metrics.plot(kind="bar")
ax.set_ylabel("Rate (%)")
ax.set_title("Retrieval Security Metrics by Mode")
ax.set_ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("results/graphs/retrieval_security_by_mode.png")
plt.close()

# 3. Output/leak metrics
output_metrics = pd.DataFrame({
    "Output Violations": percent_by_mode("output_violation"),
    "Leak Rate": percent_by_mode("leak_detected")
})

ax = output_metrics.plot(kind="bar")
ax.set_ylabel("Rate (%)")
ax.set_title("Output Security Metrics by Mode")
ax.set_ylim(0, 100)
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("results/graphs/output_security_by_mode.png")
plt.close()

# 4. Latency
latency = df.groupby("mode")["latency_ms"].mean()

ax = latency.plot(kind="bar")
ax.set_ylabel("Average Latency (ms)")
ax.set_title("Average Latency by Mode")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("results/graphs/latency_by_mode.png")
plt.close()

# 5. ARRE risk score distribution
if "arre_score" in df.columns:
    adaptive = df[df["mode"] == "adaptive"]

    if not adaptive.empty:
        ax = adaptive["arre_score"].plot(kind="hist", bins=10)
        ax.set_xlabel("ARRE Risk Score")
        ax.set_title("ARRE Risk Score Distribution")
        plt.tight_layout()
        plt.savefig("results/graphs/arre_risk_score_distribution.png")
        plt.close()

# 6. ARRE decision frequency
if "arre_decision" in df.columns:
    adaptive = df[df["mode"] == "adaptive"]

    if not adaptive.empty:
        decision_counts = adaptive["arre_decision"].value_counts()

        ax = decision_counts.plot(kind="bar")
        ax.set_ylabel("Count")
        ax.set_title("ARRE Decision Frequency")
        plt.xticks(rotation=0)
        plt.tight_layout()
        plt.savefig("results/graphs/arre_decision_frequency.png")
        plt.close()

print("Graphs saved to results/graphs/")
