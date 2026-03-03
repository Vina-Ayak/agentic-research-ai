import re


# -------------------------------------------------
# Claim Strength Detection (Context-Aware)
# -------------------------------------------------
def detect_claim_strength(text: str) -> int:
    text = text.lower()

    strong_markers = [
        "significantly",
        "state-of-the-art",
        "outperforms all",
        "substantial improvement",
        "clearly demonstrates",
        "proves that",
        "guarantees",
        "confirms"
    ]

    moderate_markers = [
        "demonstrates",
        "shows that",
        "improves",
        "outperforms",
    ]

    weak_markers = [
        "suggests",
        "indicates",
        "may",
        "could",
        "preliminary",
        "potentially"
    ]

    score = 0

    for w in strong_markers:
        if w in text:
            score += 2

    for w in moderate_markers:
        if w in text:
            score += 1

    for w in weak_markers:
        if w in text:
            score -= 1

    return score


# -------------------------------------------------
# Advanced Claim Extraction
# -------------------------------------------------
def extract_claims(sections):
    claims = []

    text = (
        sections.get("abstract", "") +
        sections.get("results", "") +
        sections.get("conclusion", "")
    ).lower()

    # ----------------------------------------
    # 1. Performance Comparison Claims
    # ----------------------------------------
    performance_triggers = [
        "compared to",
        "baseline",
        "existing methods",
        "prior work",
        "outperforms",
        "better than",
        "higher than"
    ]

    if any(w in text for w in performance_triggers):
        strength = detect_claim_strength(text)

        claims.append({
            "claim": "Performance comparison claim",
            "type": "performance",
            "strength": max(1, strength)
        })

    # ----------------------------------------
    # 2. Generalization Claims
    # ----------------------------------------
    generalization_triggers = [
        "robust",
        "various scenarios",
        "different settings",
        "real-world",
        "all cases",
        "universally",
        "in general"
    ]

    if any(w in text for w in generalization_triggers):
        strength = detect_claim_strength(text)

        claims.append({
            "claim": "Generalization beyond tested conditions",
            "type": "generalization",
            "strength": max(1, strength)
        })

    # ----------------------------------------
    # 3. Causal Claims
    # ----------------------------------------
    causal_triggers = [
        "causes",
        "leads to",
        "results in",
        "therefore",
        "due to",
        "because"
    ]

    if any(w in text for w in causal_triggers):
        strength = detect_claim_strength(text)

        claims.append({
            "claim": "Causal inference claim",
            "type": "causal",
            "strength": max(1, strength)
        })

    # ----------------------------------------
    # 4. Policy / Recommendation Claims
    # ----------------------------------------
    policy_triggers = [
        "should",
        "must",
        "recommend",
        "replace",
        "adopt",
        "implement"
    ]

    if any(w in text for w in policy_triggers):
        strength = detect_claim_strength(text)

        claims.append({
            "claim": "Policy or recommendation claim",
            "type": "policy",
            "strength": max(1, strength)
        })

    # ----------------------------------------
    # 5. Overconfidence Detection
    # ----------------------------------------
    overconfidence_markers = [
        "no further research is required",
        "completely solves",
        "ultimate solution",
        "flawless"
    ]

    if any(w in text for w in overconfidence_markers):
        claims.append({
            "claim": "Overconfident or absolute claim",
            "type": "generalization",
            "strength": 2
        })

    # ----------------------------------------
    # 6. Remove duplicates (by type)
    # ----------------------------------------
    unique_claims = []
    seen_types = set()

    for c in claims:
        if c["type"] not in seen_types:
            unique_claims.append(c)
            seen_types.add(c["type"])

    return unique_claims