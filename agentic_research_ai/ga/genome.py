from dataclasses import dataclass
import random

@dataclass
class StrategyGenome:
    reviewer_strictness: float
    disagreement_tolerance: float
    novelty_weight: float
    reproducibility_weight: float
    debate_rounds: int

def random_genome():
    return StrategyGenome(
        reviewer_strictness=random.uniform(0,1),
        disagreement_tolerance=random.uniform(0,1),
        novelty_weight=random.uniform(0,1),
        reproducibility_weight=random.uniform(0,1),
        debate_rounds=random.randint(1,4)
    )
