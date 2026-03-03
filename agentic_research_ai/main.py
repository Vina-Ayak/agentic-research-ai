from fastapi import FastAPI, UploadFile, File
from utils.pdf_parser import extract_text_from_pdf
from utils.section_splitter import split_sections
from orchestrator import run_swarm
from ga.ga_engine import GeneticAlgorithm
from agents.meta_agent import adjust_ga

app = FastAPI()

# Persistent GA instance
ga = GeneticAlgorithm()


def generate_final_conclusion(best_analysis, reproducibility_risk):
    fitness = best_analysis["fitness"]
    evidence = best_analysis.get("evidence_issues", [])
    weaknesses = best_analysis.get("weaknesses", [])

    if fitness < 0.4:
        base = "The paper demonstrates substantial methodological and evidentiary weaknesses."
    elif fitness < 0.7:
        base = "The paper shows moderate scientific rigor but contains notable limitations."
    else:
        base = "The paper demonstrates strong methodological rigor and evidentiary support."

    if evidence:
        base += " Key concerns include experimental scale, statistical validation, or internal consistency."

    if weaknesses:
        base += " Reviewer agents also detected structural weaknesses affecting reproducibility."

    base += f" Overall reproducibility risk is assessed as {reproducibility_risk}."

    return base


@app.post("/analyze-pdf")
async def analyze_pdf(file: UploadFile = File(...)):
    # 1. Read uploaded PDF
    pdf_bytes = await file.read()

    # 2. Extract full raw text (internal use)
    extracted_text = extract_text_from_pdf(pdf_bytes)

    # 3. Safe preview — only first 5 lines
    preview_lines = extracted_text.splitlines()[:5]
    extracted_text_preview = "\n".join(preview_lines)

    # 4. Split into structured sections
    sections = split_sections(extracted_text)

    fitness_scores = []
    reports = []

    # 5. Run GA population
    for genome in ga.population:
        metrics, claims, evidence, weaknesses = run_swarm(sections, genome)

        fitness = (
            0.4 * metrics["evidence_strength"]
            + 0.3 * metrics["agreement"]
            + 0.3 * metrics["resolved_conflict"]
        )

        fitness_scores.append(fitness)

        reports.append({
            "claims": claims,
            "evidence_issues": evidence,
            "weaknesses": weaknesses,
            "fitness": fitness
        })

    # 6. Evolve GA
    adjust_ga(ga, fitness_scores)
    ga.evolve(fitness_scores)

    # 7. Select best strategy
    best = max(reports, key=lambda x: x["fitness"])

    # 8. Interpret reproducibility risk
    if best["fitness"] < 0.5:
        reproducibility_risk = "high"
    elif best["fitness"] < 0.75:
        reproducibility_risk = "medium"
    else:
        reproducibility_risk = "low"

    # 9. Generate executive conclusion
    final_conclusion = generate_final_conclusion(best, reproducibility_risk)

    # 10. Clean final response
    return {
        "extracted_text_preview": extracted_text_preview,
        "paper_quality_score": round(best["fitness"], 2),
        "reproducibility_risk": reproducibility_risk,
        "final_conclusion": final_conclusion
    }