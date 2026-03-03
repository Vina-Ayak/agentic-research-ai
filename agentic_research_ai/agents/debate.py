def debate(claims, evidence_findings, weaknesses, genome):

    # --------------------------------------------------
    # 1. Weighted Disagreement (Severity-Aware)
    # --------------------------------------------------
    severity_weight = 0

    for issue in evidence_findings:
        risk = issue.get("risk", "medium")

        if risk == "high":
            severity_weight += 2
        elif risk == "medium":
            severity_weight += 1
        else:
            severity_weight += 0.5

    severity_weight += len(weaknesses)

    # --------------------------------------------------
    # 2. Claim Pressure (Strong claims increase conflict)
    # --------------------------------------------------
    claim_pressure = sum(c.get("strength", 0) for c in claims)

    total_conflict = severity_weight + (claim_pressure * 0.5)

    # --------------------------------------------------
    # 3. Simulated Reviewer Perspectives
    # --------------------------------------------------

    # Skeptical Reviewer
    skeptic_score = min(1.0, total_conflict * genome.reviewer_strictness * 0.2)

    # Optimistic Reviewer
    optimist_score = max(
        0.0,
        1 - (total_conflict * genome.disagreement_tolerance * 0.15)
    )

    # --------------------------------------------------
    # 4. Agreement Estimation
    # --------------------------------------------------
    agreement = max(0.0, 1 - (skeptic_score * 0.6 + total_conflict * 0.1))

    # --------------------------------------------------
    # 5. Conflict Resolution
    # --------------------------------------------------
    resolution_capacity = genome.disagreement_tolerance * 0.8
    resolved_conflict = max(0.0, 1 - (total_conflict * resolution_capacity * 0.2))

    # --------------------------------------------------
    # 6. Shallow Consensus Detection
    # --------------------------------------------------
    shallow_consensus = 1 if total_conflict == 0 else 0

    return {
        "agreement": round(min(1.0, agreement), 3),
        "resolved_conflict": round(min(1.0, resolved_conflict), 3),
        "shallow_consensus": shallow_consensus
    }