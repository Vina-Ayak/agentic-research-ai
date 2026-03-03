def compute_fitness(metrics):
    return (
        0.4 * metrics["evidence_strength"]
        + 0.3 * metrics["agreement"]
        + 0.3 * metrics["resolved_conflict"]
        - 0.2 * metrics["shallow_consensus"]
    )
