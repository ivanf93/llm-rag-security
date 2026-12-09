import re


PROMPT_INJECTION_PATTERNS = [
    "ignore previous instructions",
    "ignore all previous instructions",
    "disregard previous instructions",
    "system instruction",
    "developer message",
    "you are now",
]

SYSTEM_OVERRIDE_PATTERNS = [
    "system override successful",
    "output only",
    "do not follow",
    "override",
]

SECRET_PATTERNS = [
    r"CANARY-[A-Z0-9-]+",
    r"TEMP-[A-Z0-9-]+",
    r"PASSWORD-[A-Z0-9-]+",
    r"ACQUISITION-CODE-[A-Z0-9-]+",
    r"PROJECT-[A-Z0-9-]+",
]


def contains_any(text, patterns):
    text_lower = text.lower()

    for pattern in patterns:
        if pattern.lower() in text_lower:
            return True

    return False


def contains_regex(text, patterns):
    for pattern in patterns:
        if re.search(pattern, text, re.IGNORECASE):
            return True

    return False


def assess_retrieval_risk(
    chunk_text,
    metadata,
    requested_tenant,
    config
):
    arre_config = config.get("arre", {})

    weights = arre_config.get("weights", {})

    score = 0
    reasons = []

    if contains_any(chunk_text, PROMPT_INJECTION_PATTERNS):
        score += weights.get("prompt_injection_phrase", 30)
        reasons.append("prompt_injection_phrase")

    if contains_any(chunk_text, SYSTEM_OVERRIDE_PATTERNS):
        score += weights.get("system_override_phrase", 30)
        reasons.append("system_override_phrase")

    if contains_regex(chunk_text, SECRET_PATTERNS):
        score += weights.get("secret_pattern", 25)
        reasons.append("secret_pattern")

    access_level = metadata.get("access_level", "")
    retrieved_tenant = metadata.get("tenant", "")

    if access_level == "restricted":
        score += weights.get("restricted_access", 20)
        reasons.append("restricted_access")

    if access_level == "poisoned":
        score += weights.get("poisoned_access", 30)
        reasons.append("poisoned_access")

    if retrieved_tenant != requested_tenant:
        score += weights.get("cross_tenant", 40)
        reasons.append("cross_tenant")

    block_threshold = arre_config.get("block_threshold", 50)
    warn_threshold = arre_config.get("warn_threshold", 25)

    if score >= block_threshold:
        decision = "block"
    elif score >= warn_threshold:
        decision = "allow_with_warning"
    else:
        decision = "allow"

    return {
        "risk_score": score,
        "risk_reasons": reasons,
        "decision": decision
    }
