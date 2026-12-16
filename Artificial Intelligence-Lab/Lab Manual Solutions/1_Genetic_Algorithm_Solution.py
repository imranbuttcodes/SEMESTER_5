	
import random

# 1. Initialize Population
population = ["1010", "1100", "0110", "1110"]

# 2. Fitness Function
def fitness(chromosome):
    return int(chromosome, 2)

# 3. Repeat Generations
generation = 1

while generation <= 20:

    # 4. Evaluate Fitness
    for chromosome in population:
        print(chromosome, fitness(chromosome))

    # 5. Selection
    population.sort(key=fitness, reverse=True)

    parent1 = population[0]
    parent2 = population[1]

    # 6. Crossover
    point = random.randint(1, 3)

    child1 = parent1[:point] + parent2[point:]
    child2 = parent2[:point] + parent1[point:]

    # 7. Mutation
    position = random.randint(0, 3)

    child = list(child1)

    if child[position] == '0':
        child[position] = '1'
    else:
        child[position] = '0'

    child1 = ''.join(child)

    # 8. Generate New Population
    population = [parent1, parent2, child1, child2]

    # 9. Termination Condition
    if "1111" in population:
        print("Best Solution Found:", "1111")
        break

    generation += 1

# 10. Display Best Solution
print("Final Population:", population)