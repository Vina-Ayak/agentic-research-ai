def extract_claims(sections):
    claims = []

    if "outperform" in sections["abstract"]:
        claims.append({
            "claim": "Performance improvement over baselines",
            "type": "performance"
        })

    if "generalize" in sections["conclusion"]:
        claims.append({
            "claim": "Model generalizes beyond evaluated data",
            "type": "generalization"
        })

    return claims
