def review_paper(sections, genome):
    weaknesses = []

    method = sections.get("method", "").lower()
    results = sections.get("results", "").lower()
    conclusion = sections.get("conclusion", "").lower()

    # --------------------------------------------
    # 1. Methodology Depth
    # --------------------------------------------
    if len(method) < 300:
        if genome.reviewer_strictness > 0.4:
            weaknesses.append("Methodology lacks sufficient procedural detail")
    else:
        if "control" not in method and genome.reviewer_strictness > 0.6:
            weaknesses.append("No explicit control group described")

    # --------------------------------------------
    # 2. Statistical Validation
    # --------------------------------------------
    statistical_keywords = [
        "p <", "p-value", "confidence interval", "anova", "t-test"
    ]

    if not any(k in results for k in statistical_keywords):
        if genome.reproducibility_weight > 0.4:
            weaknesses.append("No statistical significance testing detected")

    # --------------------------------------------
    # 3. Overclaim Detection
    # --------------------------------------------
    strong_claim_words = [
        "proves", "clearly demonstrates", "definitive", "solves completely"
    ]

    if any(w in conclusion for w in strong_claim_words):
        if genome.reviewer_strictness > 0.3:
            weaknesses.append("Conclusion language stronger than empirical support")

    # --------------------------------------------
    # 4. Reproducibility Signals
    # --------------------------------------------
    reproducibility_markers = [
        "dataset available", "code available", "open-source", "supplementary"
    ]

    if genome.reproducibility_weight > 0.5:
        if not any(m in method for m in reproducibility_markers):
            weaknesses.append("Reproducibility artifacts not specified")

    # --------------------------------------------
    # 5. Logical Consistency
    # --------------------------------------------
    if "no improvement" in results and "effective" in conclusion:
        weaknesses.append("Conclusion contradicts reported findings")

    return weaknesses