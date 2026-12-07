# **Complete Genetic Algorithm example**

## **Problem statement**

Suppose we want to maximize the following function:

\\[ f(x)=x^2 \\]

Subject to:

\\[ 0\leq x\leq31 \\]

Our goal is to find the value of \\(x\\) that maximizes the function.

We know that 31 gives the maximum value, but imagine the algorithm doesn't know that.

**Our GA settings:**

| Parameter                 | Value          |
| ------------------------- | -------------- |
| Chromosome representation | 5-bit binary   |
| Population size           | 4              |
| Fitness function          | \\(f(x)=x^2\\) |
| Selection method          | Roulette Wheel |
| Crossover                 | Single-point   |
| Crossover point           | After 2nd bit  |
| Mutation                  | Bit flip       |
| Elitism                   | No             |
| Termination               | 2 generations  |

We'll use fixed random values for selection and mutation so that we can follow the entire calculation.

## **Step 1. Initialization (Initial population)**

First, we randomly generate four chromosomes.

Remember, because our range is 0–31, we need 5 bits to represent each number.

Our initial population is:

| Individual | Chromosome | Decimal (x) |
| ---------- | ---------- | ----------- |
| A          | 00101      | 5           |
| B          | 01010      | 10          |
| C          | 01100      | 12          |
| D          | 10100      | 20          |

These are four possible solutions to our problem.

But which one is best?

We need to calculate fitness.

## **Step 2. Fitness evaluation**

Our objective function is:

\\[ Fitness(x)=x^2 \\]

Let's calculate the fitness of each individual.

| Individual | x  | Calculation | Fitness |
| ---------- | -- | ----------- | ------- |
| A          | 5  | \\(5^2\\)   | 25      |
| B          | 10 | \\(10^2\\)  | 100     |
| C          | 12 | \\(12^2\\)  | 144     |
| D          | 20 | \\(20^2\\)  | 400     |

Total fitness:

\\[ F=25+100+144+400=669 \\]

Individual D has the highest fitness, so it is currently our best solution.

But we don't simply select D every time. We'll use Roulette Wheel Selection.

## **Step 3. Roulette Wheel Selection**

First, calculate the probability of selecting each individual.

Formula:

\\[ P(i)=\frac{Fitness(i)}{Total\ Fitness} \\]

Let's calculate:

| Individual | Fitness | Selection probability |
| ---------- | ------- | --------------------- |
| A          | 25      | 3.74%                 |
| B          | 100     | 14.95%                |
| C          | 144     | 21.52%                |
| D          | 400     | 59.79%                |
| **Total**  | **669** | **100%**              |

Now calculate cumulative probabilities.

| Individual | Probability | Cumulative probability |
| ---------- | ----------- | ---------------------- |
| A          | 0.0374      | 0.0374                 |
| B          | 0.1495      | 0.1869                 |
| C          | 0.2152      | 0.4021                 |
| D          | 0.5979      | 1.0000                 |

Our roulette wheel ranges are:

**Roulette wheel**

ABCD

Each segment represents its percentage of the total fitness.

Now let's spin the wheel four times because our population size is 4.

We'll use these random numbers:

\\[ 0.10,\quad 0.35,\quad 0.70,\quad 0.85 \\]

Selection results:

| Random number | Selected individual | Reason                    |
| ------------- | ------------------- | ------------------------- |
| 0.10          | B                   | Between 0.0374 and 0.1869 |
| 0.35          | C                   | Between 0.1869 and 0.4021 |
| 0.70          | D                   | Between 0.4021 and 1.0000 |
| 0.85          | D                   | Between 0.4021 and 1.0000 |

Selected parents

Our selected population is:

`B, C, D, D`

**Important observation:** D was selected twice because it has a higher fitness and therefore a higher selection probability.

Selection is random, so the same individual can be selected multiple times.

## **Step 4. Crossover**

We now have four selected individuals:

`B, C, D, D`

We need to produce four offspring because our population size is 4.

We'll make two pairs:

- Pair 1: B and C
- Pair 2: D and D

We'll use **single-point crossover**, with the crossover point after the second bit.

### **Pair 1: B and C**

Parent B:

`01|010`

Parent C:

`01|100`

Exchange the portions after the crossover point.

**Parents**

# **01|010**

# **01|100**

**Offspring**

# **01|100**

Offspring 1

# **01|010**

Offspring 2

Notice that the offspring have exchanged genetic information.

### **Pair 2: D and D**

Parent D:

`10|100`

Parent D:

`10|100`

After crossover:

- Offspring 3: `10100`
- Offspring 4: `10100`

Both are identical because the parents are identical.

Our offspring population is now:

| Offspring | Chromosome |
| --------- | ---------- |
| O1        | 01100      |
| O2        | 01010      |
| O3        | 10100      |
| O4        | 10100      |

## **Step 5. Mutation**

Now we introduce random changes into some offspring.

For this example, suppose mutation occurs at these positions:

- O1: Flip the fourth bit.
- O4: Flip the fifth bit.

Remember:

- 0 becomes 1.
- 1 becomes 0.

Let's see what happens.

| Offspring | Before mutation | After mutation |
| --------- | --------------- | -------------- |
| O1        | 01100           | 01110          |
| O2        | 01010           | 01010          |
| O3        | 10100           | 10100          |
| O4        | 10100           | 10101          |

For example:

O1:

`01100` → `01110`

The fourth bit changed from 0 to 1.

Our new population is:

Generation 1 created

| Individual | Chromosome | Decimal |
| ---------- | ---------- | ------- |
| A          | 01110      | 14      |
| B          | 01010      | 10      |
| C          | 10100      | 20      |
| D          | 10101      | 21      |

**Important:** Mutation doesn't always improve fitness. It simply introduces variation. We must evaluate the new population to see whether it improved.

## **Step 6. Evaluate the new generation**

Let's calculate the fitness again.

Our fitness function is still:

\\[ Fitness(x)=x^2 \\]

| Individual | x  | Fitness |
| ---------- | -- | ------- |
| A          | 14 | 196     |
| B          | 10 | 100     |
| C          | 20 | 400     |
| D          | 21 | 441     |

Compare the best individuals:

| Generation   | Best x | Best fitness |
| ------------ | ------ | ------------ |
| Initial (0)  | 20     | 400          |
| Generation 1 | 21     | 441          |

Improvement

Our best solution improved from 20 to 21!

But we're not stopping yet. Our example allows two generations.

# **Step 7. Create Generation 2**

Now we repeat the same process.

### **7.1 Roulette Wheel Selection**

Our current fitness values are:

\\[ 196,\ 100,\ 400,\ 441 \\]

Total fitness:

\\[ F=196+100+400+441=1137 \\]

Calculate selection probabilities:

| Individual | Fitness | Probability |
| ---------- | ------- | ----------- |
| A          | 196     | 17.24%      |
| B          | 100     | 8.79%       |
| C          | 400     | 35.18%      |
| D          | 441     | 38.79%      |

Cumulative probabilities:

| Individual | Cumulative probability |
| ---------- | ---------------------- |
| A          | 0.1724                 |
| B          | 0.2603                 |
| C          | 0.6121                 |
| D          | 1.0000                 |

Suppose our new random numbers are:

\\[ 0.10,\quad 0.30,\quad 0.70,\quad 0.90 \\]

Selection results:

| Random number | Selected |
| ------------- | -------- |
| 0.10          | A        |
| 0.30          | C        |
| 0.70          | D        |
| 0.90          | D        |

Our parents:

`A, C, D, D`

### **7.2 Crossover**

Pair 1: A and C

A: `01|110`

C: `10|100`

After crossover:

- Offspring 1: `01100`
- Offspring 2: `10110`

Pair 2: D and D

D: `10|101`

D: `10|101`

After crossover:

- Offspring 3: `10101`
- Offspring 4: `10101`

### **7.3 Mutation**

Suppose one mutation occurs in offspring 4, changing its second bit from 0 to 1.

`10101` → `11101`

Our new population becomes:

| Individual | Chromosome | Decimal |
| ---------- | ---------- | ------- |
| A          | 01100      | 12      |
| B          | 10110      | 22      |
| C          | 10101      | 21      |
| D          | 11101      | 29      |

### **7.4 Fitness evaluation**

Again:

\\[ Fitness(x)=x^2 \\]

| Individual | x  | Fitness |
| ---------- | -- | ------- |
| A          | 12 | 144     |
| B          | 22 | 484     |
| C          | 21 | 441     |
| D          | 29 | 841     |

New best solution

Our best solution is now:

\\[ x=29 \\]

\\[ Fitness(29)=29^2=841 \\]

Compare the progress:

| Generation   | Best x | Best fitness |
| ------------ | ------ | ------------ |
| Initial      | 20     | 400          |
| Generation 1 | 21     | 441          |
| Generation 2 | 29     | 841          |

We have significantly improved our solution!

# **Step 8. Termination**

Our termination condition was:

**Stop after two generations of evolution.**

We have now completed two generations, so the algorithm terminates and returns the best solution found.

Final result

# **29**

**Best solution found**

\\[ f(29)=29^2=841 \\]

Initial best fitness

**400**

Final best fitness

**841**

Actual global maximum

**961 (at x = 31)**

Notice something important: GA found 29, but the actual optimal answer is 31.

**Genetic Algorithm does not guarantee that it will find the global optimum.** It searches for good solutions and may find the optimal one depending on its parameters, randomness, and number of generations.

# **9. Let's visualize the complete process**

This is the entire journey we performed:

**Initial population (Generation 0)**

00101, 01010, 01100, 10100

**Fitness evaluation**

25, 100, 144, 400

**Roulette Wheel Selection**

B, C, D, D

**Crossover**

Combine parents to produce offspring

**Mutation**

Introduce random bit changes

**Generation 1**

## **Best fitness = 441**

Repeat selection, crossover, mutation and evaluation

**Generation 2**

## **Best fitness = 841**

**Termination**\
Return best solution: x = 29

# **10. What you should understand for your exam**

Let's distinguish all the important operations:

| Operation          | What happens?                      |
| ------------------ | ---------------------------------- |
| Initialization     | Generate random population         |
| Fitness evaluation | Calculate quality of each solution |
| Selection          | Select parents based on fitness    |
| Crossover          | Combine two parents                |
| Mutation           | Randomly change genes              |
| Replacement        | Form the next generation           |
| Termination        | Stop and return the best solution  |

One more important concept: **Elitism**.

In our example, we didn't use elitism. Elitism means directly preserving one or more of the best individuals into the next generation so that the best solution found so far isn't lost.

Also, in a real implementation, crossover and mutation usually happen according to probabilities, rather than always happening at predetermined positions.

# **11. Test yourself: Can you solve a GA numerical?**

Let's see whether you understand the process.

**GA numerical practice**

0/4 completed

**Q1. What is the total fitness of this population: 10, 20, 30, 40?**

90

100

110

120

**Q2. If an individual's fitness is 30 and total fitness is 100, what is its roulette selection probability?**

10%

20%

30%

40%

**Q3. Two parents are 110|00 and 001|11. What are their offspring after single-point crossover?**

11011 and 00100

11000 and 00111

11001 and 00110

11000 and 00111

**Q4. What happens during mutation?**

Parents are selected

Fitness is calculated

Genes are randomly changed

Population is terminated

Submit answers

**My advice:** Make sure you can independently solve the initial population, fitness, roulette selection, crossover, and mutation calculations. Once you can do those without help, you've understood the core numerical part of Genetic Algorithms.