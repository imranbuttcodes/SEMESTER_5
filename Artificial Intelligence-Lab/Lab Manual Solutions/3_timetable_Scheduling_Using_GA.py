import random

# Define Data

teachers = ["T1", "T2", "T3", "T4", "T5"]

rooms = ["R1", "R2", "R3", "R4"]

classes = [
    "BSCS-1", "BSCS-2", "BSCS-3",
    "BSIT-1", "BSIT-2"
]

subjects = [
    "AI", "Programming", "Database",
    "Mathematics", "Networking"
]

slots = list(range(25))

subject_teacher = {
    "AI": "T1",
    "Programming": "T2",
    "Database": "T3",
    "Mathematics": "T4",
    "Networking": "T5"
}

availability = {
    "T1": list(range(0, 20)),
    "T2": list(range(5, 25)),
    "T3": list(range(0, 25)),
    "T4": list(range(0, 20)),
    "T5": list(range(5, 25))
}


# 1. Initialize Population

def create_chromosome():

    chromosome = []

    for c in classes:
        for subject in subjects:
            for i in range(2):

                teacher = subject_teacher[subject]

                gene = [
                    c,
                    subject,
                    teacher,
                    random.choice(rooms),
                    random.choice(slots)
                ]

                chromosome.append(gene)

    return chromosome


population = []

for i in range(20):
    population.append(create_chromosome())


# 2. Fitness Function

def fitness(chromosome):

    penalty = 0

    for i in range(len(chromosome)):

        c1, s1, t1, r1, slot1 = chromosome[i]

        # Teacher availability
        if slot1 not in availability[t1]:
            penalty += 10

        for j in range(i + 1, len(chromosome)):

            c2, s2, t2, r2, slot2 = chromosome[j]

            if slot1 == slot2:

                # Teacher clash
                if t1 == t2:
                    penalty += 10

                # Room clash
                if r1 == r2:
                    penalty += 10

                # Class clash
                if c1 == c2:
                    penalty += 10

            # Consecutive same subject
            if c1 == c2 and s1 == s2:

                if slot1 // 5 == slot2 // 5:

                    if abs(slot1 - slot2) == 1:
                        penalty += 1

    return -penalty


# 3. Repeat Generations

generation = 1

while generation <= 5000:

    # 4. Evaluate Fitness

    population.sort(key=fitness, reverse=True)

    best = population[0]

    if generation % 100 == 0:
        print("Generation:", generation,
              "Fitness:", fitness(best))


    # 5. Selection

    parent1 = population[0]
    parent2 = population[1]


    # 6. Crossover

    point = random.randint(1, len(parent1) - 1)

    child1 = parent1[:point] + parent2[point:]

    child2 = parent2[:point] + parent1[point:]


    # 7. Mutation

    position = random.randint(0, len(child1) - 1)

    gene = child1[position].copy()

    gene[3] = random.choice(rooms)

    gene[4] = random.choice(slots)

    child1[position] = gene


    # 8. Generate New Population

    population = [
        parent1, parent2, child1, child2
    ] + population[2:-2]


    # 9. Termination Condition

    population.sort(key=fitness, reverse=True)

    if fitness(population[0]) == 0:

        print("Best Timetable Found!")
        break

    generation += 1


# 10. Display Best Solution

best = max(population, key=fitness)

days = [
    "Monday", "Tuesday", "Wednesday",
    "Thursday", "Friday"
]

print("Final Fitness:", fitness(best))

best = sorted(best, key=lambda gene: gene[4])

for gene in best:

    c, subject, teacher, room, slot = gene

    day = days[slot // 5]

    lecture = slot % 5 + 1

    print(day, lecture, c, subject, teacher, room)