def adjust_ga(ga, fitness_scores):
    """
    Adaptive evolutionary pressure controller.
    Adjusts mutation rate based on diversity and convergence behavior.
    """

    if not fitness_scores:
        return

    diversity = len(set(fitness_scores)) / len(fitness_scores)
    avg_fitness = sum(fitness_scores) / len(fitness_scores)
    fitness_variance = max(fitness_scores) - min(fitness_scores)

    # ------------------------------------------------
    # 1. Low diversity → Increase exploration
    # ------------------------------------------------
    if diversity < 0.3:
        ga.mutation_rate = min(0.6, ga.mutation_rate + 0.1)

    # ------------------------------------------------
    # 2. High diversity but low performance → refine
    # ------------------------------------------------
    elif diversity > 0.7 and avg_fitness < 0.5:
        ga.mutation_rate = max(0.05, ga.mutation_rate - 0.05)

    # ------------------------------------------------
    # 3. Stagnation detection
    # ------------------------------------------------
    if fitness_variance < 0.05:
        ga.mutation_rate = min(0.7, ga.mutation_rate + 0.15)

    # Keep mutation rate bounded
    ga.mutation_rate = round(max(0.01, min(ga.mutation_rate, 0.7)), 3)