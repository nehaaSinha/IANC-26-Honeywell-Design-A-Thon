import random
import pandas as pd

# -----------------------------
# Design Variable Ranges
# -----------------------------
THICKNESS_RANGE = (4.5, 6.0)      # mm
CAMBER_RANGE = (0.03, 0.06)
ANGLE_RANGE = (48, 55)            # degrees
TE_THICKNESS_RANGE = (0.5, 1.5)   # mm

POPULATION_SIZE = 10
GENERATIONS = 10
MUTATION_RATE = 0.1

# -----------------------------
# Generate Random Individual
# -----------------------------
def generate_individual():
    return {
        "thickness": random.uniform(*THICKNESS_RANGE),
        "camber": random.uniform(*CAMBER_RANGE),
        "angle": random.uniform(*ANGLE_RANGE),
        "te_thickness": random.uniform(*TE_THICKNESS_RANGE)
    }

# -----------------------------
# Fitness Function (Dummy Model)
# Higher is better
# -----------------------------
def fitness(individual):
    # Assumed relationship (for conceptual project)
    efficiency = (
        0.4 * (individual["camber"]) +
        0.3 * (1 / individual["thickness"]) +
        0.2 * (individual["angle"] / 55) +
        0.1 * (1 / individual["te_thickness"])
    )

    pressure_loss = (
        0.5 * individual["thickness"] +
        0.3 * individual["camber"] +
        0.2 * individual["te_thickness"]
    )

    # Objective: maximize efficiency, minimize loss
    score = efficiency - 0.1 * pressure_loss
    return score

# -----------------------------
# Selection (Top 50%)
# -----------------------------
def selection(population):
    sorted_pop = sorted(population, key=lambda x: fitness(x), reverse=True)
    return sorted_pop[:len(sorted_pop)//2]

# -----------------------------
# Crossover
# -----------------------------
def crossover(parent1, parent2):
    child = {}
    for key in parent1:
        child[key] = random.choice([parent1[key], parent2[key]])
    return child

# -----------------------------
# Mutation
# -----------------------------
def mutate(individual):
    if random.random() < MUTATION_RATE:
        individual["thickness"] = random.uniform(*THICKNESS_RANGE)
    if random.random() < MUTATION_RATE:
        individual["camber"] = random.uniform(*CAMBER_RANGE)
    if random.random() < MUTATION_RATE:
        individual["angle"] = random.uniform(*ANGLE_RANGE)
    if random.random() < MUTATION_RATE:
        individual["te_thickness"] = random.uniform(*TE_THICKNESS_RANGE)
    return individual

# -----------------------------
# Main Genetic Algorithm
# -----------------------------
population = [generate_individual() for _ in range(POPULATION_SIZE)]

for generation in range(GENERATIONS):
    # Evaluate fitness
    population = sorted(population, key=lambda x: fitness(x), reverse=True)

    print(f"Generation {generation+1} Best Score: {fitness(population[0]):.4f}")

    # Selection
    selected = selection(population)

    # Create next generation
    next_gen = selected.copy()

    while len(next_gen) < POPULATION_SIZE:
        parent1, parent2 = random.sample(selected, 2)
        child = crossover(parent1, parent2)
        child = mutate(child)
        next_gen.append(child)

    population = next_gen

# -----------------------------
# Final Best Design
# -----------------------------
best = sorted(population, key=lambda x: fitness(x), reverse=True)[0]

print("\nBest Optimized Design:")
print(best)

# Save results to Excel
df = pd.DataFrame(population)
df["fitness"] = df.apply(fitness, axis=1)
df.to_excel("optimized_airfoil_results.xlsx", index=False)

print("\nResults saved to optimized_airfoil_results.xlsx")

