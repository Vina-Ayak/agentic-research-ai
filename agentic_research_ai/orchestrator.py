from agents.claim_extractor import extract_claims
from agents.evidence_agent import analyze_evidence
from agents.reviewer import review_paper
from agents.debate import debate


def section_balance(sections):
    method_len = len(sections.get("method", ""))
    conclusion_len = len(sections.get("conclusion", ""))
    if method_len == 0:
        return 0
    return conclusion_len / method_len

def paper_specificity_score(sections):
    text = sections.get("results", "")
    numeric_tokens = sum(1 for w in text.split() if w.isdigit())
    return numeric_tokens
def run_swarm(sections, genome):
    # 1. Run agents
    claims = extract_claims(sections)
    evidence = analyze_evidence(sections, claims)
    weaknesses = review_paper(sections, genome)

    # 2. Evidence strength (severity-aware)
    evidence_strength = 1.0
    high_risk_count = 0

    for issue in evidence:
        if issue["risk"] == "high":
            evidence_strength *= 0.35
            high_risk_count += 1
        elif issue["risk"] == "medium":
            evidence_strength *= 0.65

    # 🔥 Fatal flaw gate (single major contradiction is enough)
    if high_risk_count >= 1:
        evidence_strength = min(evidence_strength, 0.3)

    # Escalation: multiple high-risk issues
    if high_risk_count >= 2:
        evidence_strength *= 0.5

    # 3. Section imbalance penalty
    balance = section_balance(sections)
    if balance > 0.6:
        evidence_strength *= 0.7

    # 4. Paper specificity penalty
    specificity = paper_specificity_score(sections)
    if specificity < 3:
        evidence_strength *= 0.6
    elif specificity < 6:
        evidence_strength *= 0.8

    # 5. Debate agent
    debate_metrics = debate(claims, evidence, weaknesses, genome)

    metrics = {
        "evidence_strength": round(evidence_strength, 3),
        "agreement": debate_metrics.get("agreement", 0.0),
        "resolved_conflict": debate_metrics.get("resolved_conflict", 0.0),
        "shallow_consensus": debate_metrics.get("shallow_consensus", 0)
    }

    return metrics, claims, evidence, weaknesses