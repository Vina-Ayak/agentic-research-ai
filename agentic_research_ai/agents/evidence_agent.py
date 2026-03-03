import re


# -------------------------------------------------
# 1. Result–Conclusion Semantic Mismatch
# -------------------------------------------------
def detect_result_conclusion_mismatch(sections):
    results = sections.get("results", "").lower()
    conclusion = sections.get("conclusion", "").lower()

    negative_patterns = [
        "zero",
        "no improvement",
        "failed",
        "worse",
        "not significant",
        "decline"
    ]

    strong_positive_patterns = [
        "highly effective",
        "clearly demonstrates",
        "proves",
        "strong evidence",
        "is effective",
        "cure"
    ]

    if any(n in results for n in negative_patterns) and \
       any(p in conclusion for p in strong_positive_patterns):
        return True

    return False


# -------------------------------------------------
# 2. Internal Logical Contradiction
# -------------------------------------------------
def detect_internal_contradiction(sections):
    results = sections.get("results", "").lower()

    positive_terms = ["improves", "better", "increase", "outperforms"]
    negative_terms = ["fails", "worse", "reduction", "no improvement"]

    return any(p in results for p in positive_terms) and \
           any(n in results for n in negative_terms)


# -------------------------------------------------
# 3. Statistical Evidence Detection (Expanded)
# -------------------------------------------------
def detect_statistical_evidence(text: str) -> bool:
    text = text.lower()

    statistical_patterns = [
        r"p\s*[<=>]\s*0?\.\d+",
        r"confidence interval",
        r"\bci\b",
        r"±\s*\d",
        r"standard deviation",
        r"std\.?",
        r"anova",
        r"t-test",
        r"regression"
    ]

    return any(re.search(pattern, text) for pattern in statistical_patterns)


# -------------------------------------------------
# 4. Experimental Scale Estimation (Smarter)
# -------------------------------------------------
def estimate_experiment_scale(text: str) -> int:
    text = text.lower()

    patterns = [
        r"(\d+)\s+(subjects|participants|samples|plants|mice|patients|trials|runs)",
        r"n\s*=\s*(\d+)"
    ]

    values = []
    for pattern in patterns:
        matches = re.findall(pattern, text)
        for match in matches:
            if isinstance(match, tuple):
                values.append(int(match[0]))
            else:
                values.append(int(match))

    # If experiment context exists but no explicit count → assume pilot
    if not values and any(w in text for w in ["experiment", "treatment", "group", "cohort"]):
        return 10

    return max(values) if values else 0


# -------------------------------------------------
# 5. Methodology Rigor Assessment
# -------------------------------------------------
def assess_methodological_rigor(text: str) -> float:
    text = text.lower()

    indicators = {
        "control_group": "control" in text,
        "randomization": "random" in text,
        "measurement_defined": any(w in text for w in ["measured", "quantified", "calculated"]),
        "clear_formula": "=" in text and "where" in text,
    }

    score = sum(indicators.values()) / len(indicators)
    return round(score, 2)


# -------------------------------------------------
# 6. Reference Quality Check
# -------------------------------------------------
def assess_reference_quality(text: str) -> str:
    text = text.lower()

    if "doi" in text:
        return "high"

    if any(w in text for w in ["blog", "dream", "unknown", "wikipedia"]):
        return "low"

    if "journal" in text or re.search(r"\(\d{4}\)", text):
        return "medium"

    return "unknown"


# -------------------------------------------------
# 7. Main Evidence Analysis
# -------------------------------------------------
def analyze_evidence(sections, claims):
    findings = []

    method_text = sections.get("method", "")
    results_text = sections.get("results", "")
    references_text = sections.get("references", "")
    combined_text = (method_text + " " + results_text).lower()

    scale = estimate_experiment_scale(combined_text)
    has_stats = detect_statistical_evidence(results_text)
    methodology_score = assess_methodological_rigor(combined_text)
    reference_quality = assess_reference_quality(references_text)

    # ---------------------------------------------
    # A. Experimental Scale Severity
    # ---------------------------------------------
    if scale == 0:
        findings.append({
            "claim": "Experimental scale",
            "risk": "high",
            "reason": "No measurable experimental scale detected"
        })
    elif scale < 20:
        findings.append({
            "claim": "Experimental scale",
            "risk": "medium",
            "reason": f"Very small experimental scale ({scale})"
        })
    elif scale < 100:
        findings.append({
            "claim": "Experimental scale",
            "risk": "low",
            "reason": f"Moderate experimental scale ({scale})"
        })

    # ---------------------------------------------
    # B. Statistical Validation
    # ---------------------------------------------
    if not has_stats:
        findings.append({
            "claim": "Statistical validation",
            "risk": "medium",
            "reason": "No formal statistical validation detected"
        })

    # ---------------------------------------------
    # C. Methodology Weakness
    # ---------------------------------------------
    if methodology_score < 0.5:
        findings.append({
            "claim": "Methodological rigor",
            "risk": "medium",
            "reason": f"Low methodological clarity score ({methodology_score})"
        })

    # ---------------------------------------------
    # D. Reference Quality
    # ---------------------------------------------
    if reference_quality == "low":
        findings.append({
            "claim": "Reference credibility",
            "risk": "high",
            "reason": "References appear non-academic or unreliable"
        })

    # ---------------------------------------------
    # E. Internal Contradictions
    # ---------------------------------------------
    if detect_internal_contradiction(sections):
        findings.append({
            "claim": "Internal consistency",
            "risk": "high",
            "reason": "Conflicting performance claims detected"
        })

    # ---------------------------------------------
    # F. Claim-Evidence Alignment
    # ---------------------------------------------
    for claim in claims:
        claim_type = claim.get("type", "")
        strength = claim.get("strength", 0)
        claim_text = claim.get("claim", "")

        if claim_type == "generalization" and scale < 50:
            findings.append({
                "claim": claim_text,
                "risk": "medium",
                "reason": f"Generalization claim based on limited sample size ({scale})"
            })

        if claim_type == "performance" and not has_stats:
            findings.append({
                "claim": claim_text,
                "risk": "medium",
                "reason": "Performance claim lacks statistical support"
            })

        if strength > 1 and methodology_score < 0.6:
            findings.append({
                "claim": claim_text,
                "risk": "high",
                "reason": "Strong claim language with insufficient methodological support"
            })

    # ---------------------------------------------
    # G. Result–Conclusion Mismatch
    # ---------------------------------------------
    if detect_result_conclusion_mismatch(sections):
        findings.append({
            "claim": "Result–Conclusion consistency",
            "risk": "high",
            "reason": "Conclusions contradict reported results"
        })

    return findings