import random
from ga.genome import random_genome
from ga.fitness import compute_fitness

class GeneticAlgorithm:
    def __init__(self, population_size=6):
        self.population = [random_genome() for _ in range(population_size)]
        self.mutation_rate = 0.1

    def evolve(self, results):
        scored = list(zip(self.population, results))
        scored.sort(key=lambda x: x[1], reverse=True)

        survivors = scored[:len(scored)//2]
        new_population = [g for g,_ in survivors]

        while len(new_population) < len(self.population):
            parent = random.choice(new_population)
            child = self.mutate(parent)
            new_population.append(child)

        self.population = new_population

    def mutate(self, genome):
        if random.random() < self.mutation_rate:
            genome.reviewer_strictness = min(1,max(0, genome.reviewer_strictness + random.uniform(-0.1,0.1)))
        return genome
