# **1. What is a Genetic Algorithm?**

A **Genetic Algorithm** is a search and optimization algorithm that finds good or near-optimal solutions to complex problems by mimicking natural selection, reproduction, and mutation.

In simple words:

> Genetic Algorithm generates multiple possible solutions, evaluates their quality, selects the better ones, combines them, and introduces small random changes to produce potentially better solutions.

It repeats this process until it finds a satisfactory solution.

# **2. First, understand the biological inspiration**

Think about natural evolution.

In nature:

1. Organisms have different characteristics.
2. Some organisms are better adapted to their environment.
3. Better-adapted organisms have a higher chance of reproduction.
4. Their offspring inherit characteristics from their parents.
5. Mutations introduce new variations.
6. Over generations, the population may become better adapted.

Genetic Algorithms use the same concept to solve computational problems.

[Giải thuật Di truyền: Từ Mã hóa Nhị phân đến Tối ưu Giá trị Thực - AIO Conquer Blog](https://images.openai.com/static-rsc-4/CRAIe2kdbkArwLbG9f98mSfGOz-wNfTzwX9HcXYPVLKw1bRvPKobbx4F7quyejtNAM4w4CjlsUFwWSw15U733sr4teci_YQk0T1b2H255-1lCM3RXTsbpUUyM7-NcoXM3NTksOmDJTy5FKT-OGShR957BiJ7KuXpi9Cv1Y79c-4?purpose=inline)

[aioconquer.aivietnam.edu.vn](https://aioconquer.aivietnam.edu.vn/posts/giai-thuat-di-truyen-tu-ma-hoa-nhi-phan-den-toi-uu-gia-tri-thuc-3?utm_source=chatgpt.com)

# **3. Important terminology in Genetic Algorithms**

Before understanding the algorithm, let's understand its vocabulary.

| Biological concept | Genetic Algorithm concept         |
| ------------------ | --------------------------------- |
| Organism           | Candidate solution                |
| Population         | Collection of candidate solutions |
| Chromosome         | Representation of a solution      |
| Gene               | A part of a chromosome            |
| Fitness            | Quality of a solution             |
| Natural selection  | Parent selection                  |
| Crossover          | Combining two parents             |
| Mutation           | Randomly changing genes           |
| Generation         | One iteration of the algorithm    |

Let's understand these with an example.

Suppose we want to maximize this function:

\\[ f(x)=x^2 \\]

Where:

\\[ 0 \leq x \leq 31 \\]

Our objective is to find the value of \\(x\\) that produces the maximum result.

The maximum possible value is:

\\[ f(31)=31^2=961 \\]

But imagine we don't know the answer. We will use a Genetic Algorithm to find it.

# **4. How does Genetic Algorithm work?**

There are five major steps.

[Optimizing the Sustainable Multimodal Freight Transport and Logistics System Based on the Genetic Algorithm](https://images.openai.com/static-rsc-4/ewBx0gPtFn3YYoDS1kwb7SUj96cd7yzdCT0wL74ULrYD9sNj6g0guMmIG9h8P8VSOXYVav7pC9oiXjagPI-PAASd3e1iBFVeD84srX79d_X8IodjQVSI3VdxC94kUiLB8b-0M8Dszh-2jzEB8QANxJ_fiTfY-aiDbjsX50mtRyU?purpose=inline)

[mdpi.com](https://www.mdpi.com/2071-1050/14/18/11577?utm_source=chatgpt.com)

## **Step 1: Initialization**

First, we generate a random population of possible solutions.

Since our values range from 0 to 31, we can represent each solution using 5-bit binary chromosomes.

For example:

| Chromosome | Decimal (x) |
| ---------- | ----------- |
| 00101      | 5           |
| 01010      | 10          |
| 01100      | 12          |
| 10100      | 20          |

These four chromosomes form our initial population.

Notice that each chromosome represents one possible solution.

## **Step 2: Fitness Evaluation**

Now we calculate the fitness of every individual.

Our fitness function is:

\\[ Fitness(x)=x^2 \\]

| Chromosome | x  | Fitness |
| ---------- | -- | ------- |
| 00101      | 5  | 25      |
| 01010      | 10 | 100     |
| 01100      | 12 | 144     |
| 10100      | 20 | 400     |

**Higher fitness means a better solution** in this maximization problem.

## **Step 3: Selection**

Now we select individuals to become parents.

The idea is:

- Individuals with higher fitness generally have a higher probability of being selected.
- Individuals with lower fitness generally have a lower probability.

For example, suppose we select:

- Parent 1: `01100` (12)
- Parent 2: `10100` (20)

There are different selection methods, such as:

- Roulette Wheel Selection
- Tournament Selection
- Rank Selection

We'll study these separately.

## **Step 4: Crossover**

Now comes the interesting part!

**Crossover combines genetic information from two parents to produce new offspring.**

Suppose:

**Parent chromosomes**

Parent 1

# **011|00**

Parent 2

# **101|00**

**After crossover (single-point)**

# **011**

# **00**

# **01100**

# **101**

# **00**

# **10100**

We exchange the portions after the crossover point. Here, both parents happen to have the same ending bits, so the offspring remain unchanged.

Let's use a more interesting example:

Parent 1: `011|10`

Parent 2: `101|01`

After exchanging the portions:

Offspring 1: `01101`

Offspring 2: `10110`

These offspring contain genetic information from both parents.

## **Step 5: Mutation**

Mutation introduces random changes into chromosomes.

For example:

Before mutation:

`01101`

After mutation:

`01111`

One bit changed from `0` to `1`.

Why do we need mutation?

Because without mutation, the algorithm may lose diversity and become stuck in a local optimum.

Mutation helps explore new possible solutions.

# **5. Repeat the process (New Generation)**

After crossover and mutation, we have new offspring.

Now:

1. Evaluate their fitness.
2. Select parents again.
3. Perform crossover.
4. Perform mutation.
5. Create another generation.

This process continues until a termination condition is met.

Examples of termination conditions:

- Maximum number of generations reached.
- A satisfactory fitness value is achieved.
- No significant improvement occurs over several generations.

# **6. Complete Genetic Algorithm flow**

**Initialize Population**

Generate random chromosomes

**Fitness Evaluation**

Calculate solution quality

**Selection**

Select parents

**Crossover**

Combine parent chromosomes

**Mutation**

Introduce random changes

**Termination condition met?**

YES

**Return best solution**

NO

**Next generation**

Repeat evaluation and reproduction

# **7. Applications of Genetic Algorithms**

Genetic Algorithms are used in:

- **Scheduling:** Finding optimal employee or university timetables.
- **Route optimization:** Finding efficient routes.
- **Feature selection:** Selecting useful features for machine learning.
- **Engineering:** Optimizing designs and configurations.
- **Robotics:** Finding suitable movement strategies.
- **Resource allocation:** Distributing limited resources efficiently.

# **8. Important advantages and disadvantages**

| Advantages                               | Disadvantages                            |
| ---------------------------------------- | ---------------------------------------- |
| Can explore large search spaces          | Can be computationally expensive         |
| Does not require gradient information    | No guarantee of global optimum           |
| Can escape some local optima             | Requires parameter tuning                |
| Works with complex optimization problems | Fitness function design can be difficult |

## **Let's check your understanding!**

**Three quick MCQs**

0/3 answered

**1. What does a chromosome represent in a Genetic Algorithm?**

A collection of populations

A candidate solution

The fitness function

A termination condition

**2. What is the primary purpose of crossover?**

Calculate fitness

Introduce random changes

Combine genetic information from parents

Terminate the algorithm

**3. Why is mutation important?**

To calculate fitness

To introduce diversity

To select the best parent

To stop the algorithm

Check answers

**My recommendation:** Before moving to GA numerical problems, make sure you understand the difference between these three operations:

- Selection = Choosing parents.
- Crossover = Combining parents.
- Mutation = Randomly changing genes.

These three concepts are the heart of Genetic Algorithms.