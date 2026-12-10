 UNIVERSITY OF CENTRAL PUNJAB
FOIT – Operating Systems
GL-7: Achieving Multiprocessing
1. Introduction to GL-7

The purpose of this lab is to understand multiprocessing and CPU affinity in Linux.

Modern computers have multiple CPU cores and logical processors. The operating system can execute different processes on different CPUs.

In this lab, we learn how to:

Find the number of available CPUs.
Select a particular CPU for a process.
Set CPU affinity programmatically.
Create child processes using fork().
Execute Linux commands using execl().
Communicate between processes using pipes.
Divide a large calculation among multiple CPUs.
Combine results produced by different processes.
2. Important Concepts

Before understanding the three tasks, we need to understand some basic concepts.

2.1 What is Multiprocessing?

Multiprocessing means using multiple processes to perform tasks.

For example, suppose we have three tasks:

Calculate average.
Find minimum and maximum.
Sort numbers.

Instead of performing all three tasks one after another, we can create three child processes.

Each child performs one task.

This allows the operating system to execute them independently, potentially at the same time.

2.2 What is CPU Affinity?

CPU affinity is a mechanism that allows us to restrict a process to specific CPUs.

For example, suppose a computer has four logical CPUs:

CPU 0
CPU 1
CPU 2
CPU 3

Normally, the operating system scheduler can move a process between CPUs.

But using CPU affinity, we can restrict a process to CPU 2.

Now that process will only execute on CPU 2, provided that CPU is permitted by the system.

This is also called CPU pinning.

2.3 What is an Affinity Mask?

An affinity mask represents the CPUs on which a process is allowed to execute.

For example:

1111


Means all four CPUs are allowed.

0101


Means CPU 0 and CPU 2 are allowed.

Remember that the rightmost bit represents CPU 0.

CPU	Bit	Status
CPU 0	1	Allowed
CPU 1	0	Not allowed
CPU 2	1	Allowed
CPU 3	0	Not allowed
2.4 What is cpu_set_t?

cpu_set_t is a special C data type used to store CPU selections.

Example:

cpu_set_t set;


It creates a CPU set named set.

We use this data type with CPU affinity functions.

2.5 Important CPU Affinity Functions
CPU_ZERO()
CPU_ZERO(&set);


Removes all CPU selections from the set.

CPU_SET()
CPU_SET(2, &set);


Adds CPU 2 to the CPU set.

CPU_CLR()
CPU_CLR(2, &set);


Removes CPU 2 from the CPU set.

CPU_ISSET()
CPU_ISSET(2, &set);


Checks whether CPU 2 is selected.

CPU_COUNT()
CPU_COUNT(&set);


Returns the number of selected CPUs.

sched_setaffinity()
sched_setaffinity(0, sizeof(set), &set);


Applies CPU affinity to the specified process.

Here:

0 means the current process.
sizeof(set) represents the size of the CPU set.
&set is the address of the CPU set.
sched_getaffinity()
sched_getaffinity(0, sizeof(set), &set);


Gets the current process's CPU affinity.

sched_getcpu()
sched_getcpu();


Returns the CPU number on which the calling process is currently executing.

2.6 Finding the Number of CPUs

We use:

get_nprocs();


Returns the number of currently available processors.

get_nprocs_conf();


Returns the number of processors configured by the operating system.

We can also use:

sysconf(_SC_NPROCESSORS_ONLN);


Returns the number of online processors.

2.7 What is fork()?

fork() is a Linux system call used to create a child process.

Example:

fork();


It creates a new process.

Return values:

0: The current process is the child.
Positive value: The current process is the parent.
-1: Process creation failed.

Process structure:

Parent Process
      |
    fork()
      |
  -----------
  |         |
Parent    Child


The child inherits many properties of its parent, including CPU affinity.

2.8 What is wait()?
wait(NULL);


The parent process waits until a child process finishes.

It helps prevent the parent from finishing before its children.

2.9 What is exec()?

The exec family of functions replaces the current process image with another program.

Example:

execl("/bin/sh", "sh", "-c", command, NULL);


This executes a command through the Linux shell.

2.10 What is a Pipe?

A pipe is a mechanism for communication between processes.

It allows one process to send data to another process.

We create a pipe using:

int fd[2];
pipe(fd);


There are two ends:

fd[0]: Reading end.
fd[1]: Writing end.

Writing data:

write(fd[1], &data, sizeof(data));


Reading data:

read(fd[0], &data, sizeof(data));

3. TASK 1: CPU Selection and Command Execution
Objective

Write a C program that displays the number of available CPUs, allows the user to select one CPU, and executes all user commands on that selected CPU.

3.1 Understanding the Task

Suppose our computer has four available CPUs.

The program displays:

Available CPUs: 4

CPU 0
CPU 1
CPU 2
CPU 3


Now the program asks:

Select CPU:


Suppose the user enters:

2


The program restricts itself to CPU 2.

After that, the user can enter Linux commands:

CPU-2> ls
CPU-2> pwd
CPU-2> date
CPU-2> whoami
CPU-2> exit


All these commands execute with CPU affinity restricted to CPU 2.

3.2 Header Files

We use the following header files:

#define _GNU_SOURCE
#include <stdio.h>
#include <stdlib.h>
#include <unistd.h>
#include <sched.h>
#include <string.h>
#include <sys/wait.h>


Their purposes:

Header	Purpose
stdio.h	Input and output functions
stdlib.h	Provides exit()
unistd.h	Provides fork() and execl()
sched.h	CPU affinity functions
string.h	String handling functions
sys/wait.h	Provides wait()

_GNU_SOURCE enables GNU-specific features required by the CPU affinity macros.

3.3 Declaring Variables
int cpus, choice;
cpu_set_t set;
char command[100];


Explanation:

cpus: Stores the number of available CPUs.
choice: Stores the CPU selected by the user.
set: Stores CPU selections.
command: Stores the Linux command entered by the user.
3.4 Finding Available CPUs
cpus = sysconf(_SC_NPROCESSORS_ONLN);


This statement finds the number of online processors.

For example:

cpus = 4;


Now we display the CPUs:

printf("Available CPUs: %d\n", cpus);

for(int i = 0; i < cpus; i++)
    printf("CPU %d\n", i);


The loop displays CPU numbers starting from zero.

3.5 Taking CPU Selection
printf("Select CPU: ");
scanf("%d", &choice);
getchar();


scanf() takes the CPU number from the user.

getchar() removes the leftover newline character from the input buffer.

3.6 Validating CPU Selection
if(choice < 0 || choice >= cpus)
{
    printf("Invalid CPU!\n");
    return 1;
}


This checks whether the selected CPU number is valid.

For four CPUs, valid numbers are:

0, 1, 2, 3

3.7 Setting CPU Affinity

This is the most important part of Task 1.

CPU_ZERO(&set);


Clears all CPU selections.

CPU_SET(choice, &set);


Selects the CPU entered by the user.

sched_setaffinity(0, sizeof(set), &set);


Applies the selected CPU affinity to the current process.

For example, if the user selects CPU 2, the process is restricted to CPU 2.

We should check whether the operation succeeds:

if(sched_setaffinity(0, sizeof(set), &set) == -1)
{
    perror("Affinity error");
    return 1;
}

3.8 Taking Commands from the User

We use an infinite loop:

while(1)
{
    printf("CPU-%d> ", choice);
}


This keeps the program running until the user enters exit.

To read commands:

fgets(command, sizeof(command), stdin);


fgets() reads the command entered by the user.

For example:

ls


The command is stored in the character array.

We remove the newline character:

command[strcspn(command, "\n")] = '\0';

3.9 Checking the Exit Command
if(strcmp(command, "exit") == 0)
    break;


strcmp() compares two strings.

If the user enters exit, the loop terminates.

3.10 Creating a Child Process
if(fork() == 0)
{
    execl("/bin/sh", "sh", "-c", command, NULL);
    perror("Command failed");
    exit(1);
}
else
{
    wait(NULL);
}


Explanation:

First, fork() creates a child process.

The child executes the command using execl().

The parent waits using wait(NULL) until the command finishes.

Why does the child execute on the selected CPU?

Because the child inherits the CPU affinity of its parent.

The execution sequence is:

Select CPU
    |
Set CPU affinity
    |
Parent process
    |
   fork()
    |
Child process
    |
   execl()
    |
Execute Linux command


Therefore, the child process and its shell command are restricted to the selected CPU.

3.11 Main Functions Used in Task 1
Function	Purpose
sysconf()	Finds online CPUs
CPU_ZERO()	Clears CPU selections
CPU_SET()	Selects a CPU
sched_setaffinity()	Applies CPU affinity
fork()	Creates child process
execl()	Executes shell command
wait()	Makes parent wait
fgets()	Reads user command
strcmp()	Compares strings
4. TASK 2: Statistical Calculations Using Three Child Processes
Objective

Write a C program that accepts numbers through command-line arguments and creates three child processes.

Each child performs a different statistical calculation.

The three calculations are:

Average of numbers.
Minimum and maximum values.
Sorting numbers in ascending order.

Each child process should execute on a separate CPU.

4.1 Understanding the Task

Suppose we execute:

./task2 90 81 78 95 79 72 85


The program receives seven numbers.

It creates three child processes.

Parent Process
      |
   fork()
      |
-----------------------
|          |          |
Child 1    Child 2    Child 3
|          |          |
Average    Min/Max    Sorting
|          |          |
CPU 0      CPU 1      CPU 2


Each child performs its own calculation.

4.2 Reading Command-Line Arguments

Our main function is:

int main(int argc, char *argv[])


There are two important variables:

argc

Stores the total number of command-line arguments, including the program name.

For:

./task2 90 81 78 95


The value is:

argc = 5

argv

Stores all command-line arguments as strings.

argv[0] = "./task2"
argv[1] = "90"
argv[2] = "81"
argv[3] = "78"
argv[4] = "95"


We calculate the number of actual input numbers:

int n = argc - 1;


We subtract one because argv[0] contains the program name.

4.3 Converting Strings into Integers

Command-line arguments are received as strings.

We use:

atoi(argv[i + 1]);


atoi() converts a string into an integer.

For example:

atoi("90") = 90


We store the converted numbers in an array:

int a[n];

for(int i = 0; i < n; i++)
    a[i] = atoi(argv[i + 1]);


Now our array contains:

90 81 78 95 79 72 85

4.4 Finding Available CPUs
int cpus = sysconf(_SC_NPROCESSORS_ONLN);


This finds the number of online CPUs.

We need at least three CPUs for this simple implementation because each child is assigned CPU 0, CPU 1, or CPU 2.

The selected CPUs must also be permitted by the current process's affinity settings.

4.5 Creating Three Child Processes
for(int j = 0; j < 3; j++)
{
    pid_t pid = fork();


This loop creates three child processes.

The variable j identifies the child:

j	Child	CPU
0	Child 1	CPU 0
1	Child 2	CPU 1
2	Child 3	CPU 2
4.6 Assigning CPUs to Children

Inside the child process:

cpu_set_t set;

CPU_ZERO(&set);
CPU_SET(j, &set);

sched_setaffinity(0, sizeof(set), &set);


Explanation:

CPU_ZERO() clears the CPU set.
CPU_SET(j, &set) selects the CPU corresponding to the child.
sched_setaffinity() applies the affinity.

Therefore, each child is assigned a different CPU.

4.7 Child 1: Calculating Average

The average formula is:

Average = Sum of numbers / Total numbers


Code:

int sum = 0;

for(int i = 0; i < n; i++)
    sum += a[i];

printf("Average = %.2f", (float)sum / n);


For our input:

90 + 81 + 78 + 95 + 79 + 72 + 85 = 580


There are seven numbers.

Average = 580 / 7

Average = 82.86


Child 1 displays the average.

4.8 Child 2: Finding Minimum and Maximum

Minimum means the smallest number.

Maximum means the largest number.

Initially:

int min = a[0];
int max = a[0];


We assume the first number is both the minimum and maximum.

Then we compare every remaining number.

for(int i = 1; i < n; i++)
{
    if(a[i] < min)
        min = a[i];

    if(a[i] > max)
        max = a[i];
}


For our input:

90 81 78 95 79 72 85


The smallest number is:

Minimum = 72


The largest number is:

Maximum = 95


Child 2 displays these values.

4.9 Child 3: Sorting Numbers

Sorting means arranging numbers in ascending or descending order.

Our program uses ascending order.

We compare two numbers:

if(a[i] > a[k])


If the first number is greater than the second number, we swap them.

int temp = a[i];
a[i] = a[k];
a[k] = temp;


Here, temp temporarily stores a number during swapping.

After all comparisons, the sorted array becomes:

72 78 79 81 85 90 95


Child 3 displays the sorted list.

4.10 Parent Waiting for Children

After creating all three child processes, the parent executes:

for(int i = 0; i < 3; i++)
    wait(NULL);


This makes the parent wait until all three children finish.

Without waiting, the parent could terminate before the children complete their calculations.

4.11 Why Can Output Order Change?

The three child processes execute independently.

The operating system scheduler decides which process executes first.

Therefore, output might appear in different orders.

For example:

Average = 82.86

Minimum = 72
Maximum = 95

Sorted List: 72 78 79 81 85 90 95


Or the sorting result might appear first.

Both are correct.

4.12 Main Functions Used in Task 2
Function	Purpose
argc	Number of command-line arguments
argv	Stores command-line arguments
atoi()	Converts strings into integers
fork()	Creates child processes
CPU_ZERO()	Clears CPU set
CPU_SET()	Selects CPU
sched_setaffinity()	Assigns CPU affinity
wait()	Waits for child processes
exit()	Terminates child process
5. TASK 3: Parallel Calculation of Pi Using Multiple CPUs
Objective

Write a program that divides the calculation of Pi into multiple smaller tasks.

The number of tasks should be equal to the number of available CPUs.

Each child process calculates a portion of Pi on a separate CPU.

Finally, the parent process combines all partial results.

5.1 Understanding the Task

We are given a serial program that calculates Pi using numerical integration.

The original program uses:

long int nsteps = 10000000;


This means it performs 10 million iterations.

The main problem with the serial program is that one process performs all 10 million iterations.

We want to divide this work among multiple CPUs.

Suppose our computer has four available CPUs.

Instead of one process doing all 10 million iterations:

One Process
10,000,000 iterations


We create four child processes:

Parent Process
      |
   fork()
      |
---------------------------
|        |        |       |
Child 1  Child 2  Child 3 Child 4
|        |        |       |
CPU 0    CPU 1    CPU 2   CPU 3
|        |        |       |
2.5M     2.5M     2.5M    2.5M
iterations each


Each child calculates a partial result.

The parent combines all results to obtain Pi.

5.2 Understanding the Formula

We use the following formula:

Pi = Integral from 0 to 1 of 4/(1+x*x) dx


The program approximates this integral using numerical integration.

First, we calculate:

dx = 1.0 / nsteps;


Here:

dx represents the width of each interval.
nsteps represents the total number of intervals.

For 10 million iterations:

dx = 1.0 / 10000000


Then we calculate:

x = (i + 0.5) * dx;


This calculates the midpoint of each interval.

Next:

sum += 4.0 / (1.0 + x * x);


This evaluates the function at that midpoint and adds it to the running sum.

Finally:

pi = sum * dx;


This produces the approximation of Pi.

The expected result is approximately:

3.141592653590

5.3 Finding Available CPUs
int cpus = sysconf(_SC_NPROCESSORS_ONLN);


This finds the number of online CPUs.

For example:

cpus = 4;


We will create four child processes.

5.4 Calculating dx
long int nsteps = 10000000;

double dx = 1.0 / nsteps;


We use 10 million iterations.

dx is the width of each interval.

All child processes use the same dx.

5.5 Creating a Pipe
int fd[2];
pipe(fd);


Why do we need a pipe?

Because each child calculates only a partial Pi value.

The parent needs to collect all partial values and combine them.

A pipe allows children to send their calculated results to the parent.

The two ends are:

fd[0] = Reading end
fd[1] = Writing end


Children write their results.

The parent reads those results.

5.6 Creating Child Processes
for(int j = 0; j < cpus; j++)
{
    if(fork() == 0)
    {
        // Child code
    }
}


This loop creates a number of child processes equal to the number of online CPUs.

For four CPUs, four children are created.

5.7 Assigning Each Child to a Separate CPU

Inside each child:

cpu_set_t set;

CPU_ZERO(&set);
CPU_SET(j, &set);

sched_setaffinity(0, sizeof(set), &set);


Explanation:

CPU_ZERO() clears the CPU set.
CPU_SET(j, &set) selects the CPU corresponding to the child.
sched_setaffinity() applies CPU affinity.

For example:

Child	CPU
Child 1	CPU 0
Child 2	CPU 1
Child 3	CPU 2
Child 4	CPU 3

This assumes those CPU IDs are available to the program.

5.8 Dividing the Work

This is another important part of Task 3.

We divide the total iterations among all child processes.

long int start = j * (nsteps / cpus);

long int end;

if(j == cpus - 1)
    end = nsteps;
else
    end = (j + 1) * (nsteps / cpus);


Suppose:

nsteps = 10000000
cpus = 4


Each child gets:

10000000 / 4 = 2500000 iterations


The division looks like this:

Child	Start	End
Child 1	0	2,500,000
Child 2	2,500,000	5,000,000
Child 3	5,000,000	7,500,000
Child 4	7,500,000	10,000,000

The last child ends at nsteps to ensure that all iterations are included, even if the total cannot be divided evenly.

5.9 Calculating Partial Pi

Each child performs its own loop:

double sum = 0.0;

for(long int i = start; i < end; i++)
{
    double x = (i + 0.5) * dx;

    sum += 4.0 / (1.0 + x * x);
}


Each child calculates only its assigned portion of the integral.

After completing its iterations:

double result = sum * dx;


This calculates the child's partial contribution to Pi.

Remember:

Each child does NOT calculate the complete Pi.

Each child calculates only a portion.

5.10 Sending Results to Parent

After calculating its partial result, the child executes:

write(fd[1], &result, sizeof(result));


This sends the partial result through the pipe.

The parent receives the result using:

read(fd[0], &result, sizeof(result));


The parent collects the results produced by the children.

5.11 Combining Partial Results

The parent initializes:

double pi = 0.0;


Then it receives each child's result:

for(int i = 0; i < cpus; i++)
{
    double result;

    read(fd[0], &result, sizeof(result));

    pi += result;
}


Each received partial result is added to pi.

After receiving all results, the parent has the final approximation of Pi.

For example:

Child 1 = Partial result 1
Child 2 = Partial result 2
Child 3 = Partial result 3
Child 4 = Partial result 4

Final Pi = Result 1 + Result 2 + Result 3 + Result 4

5.12 Waiting for Children
for(int i = 0; i < cpus; i++)
    wait(NULL);


The parent waits for all child processes to finish.

Finally:

printf("Final value of PI = %.12f\n", pi);


Displays the calculated value of Pi.

Expected output:

Available CPUs: 4

Final value of PI = 3.141592653590


The actual number of CPUs depends on the system.

5.13 Main Functions Used in Task 3
Function	Purpose
sysconf()	Finds available CPUs
pipe()	Creates communication channel
fork()	Creates child processes
CPU_ZERO()	Clears CPU selections
CPU_SET()	Selects CPU
sched_setaffinity()	Assigns CPU affinity
write()	Sends partial result
read()	Receives partial result
wait()	Waits for children
6. Difference Between All Three Tasks
Feature	Task 1	Task 2	Task 3
Main purpose	Execute commands on selected CPU	Calculate statistics	Calculate Pi
Child processes	One per command	Three	Equal to online CPUs
CPU selection	User selects	Program assigns	Program assigns
fork()	Yes	Yes	Yes
CPU affinity	Yes	Yes	Yes
execl()	Yes	No	No
pipe()	No	No	Yes
wait()	Yes	Yes	Yes
Main calculation	Shell commands	Average, min, max, sorting	Numerical integration
7. Most Important Viva Questions
General Questions

Q1. What is multiprocessing?

Multiprocessing is the execution of multiple processes to perform different tasks.

Q2. What is CPU affinity?

CPU affinity restricts a process to a particular CPU or a group of CPUs.

Q3. What is CPU pinning?

CPU pinning is another name for restricting a process to specific CPUs.

Q4. What is a logical processor?

A logical processor is a processing unit that the operating system recognizes and schedules work on. A physical CPU core may expose multiple logical processors through hyperthreading or SMT.

Q5. What is the difference between configured and available processors?

Configured processors are those detected and configured by the operating system. Available processors are those currently online and available according to the relevant CPU-counting function.

Q6. What is a CPU affinity mask?

It is a bitmask representing which CPUs a process is allowed to use.

Task 1 Questions

Q7. What is the purpose of Task 1?

To allow the user to select a CPU and execute Linux commands with affinity restricted to that CPU.

Q8. Why do we use execl()?

To execute Linux shell commands through /bin/sh.

Q9. Why do we use fork()?

To create a child process that executes the command.

Q10. Why does the child inherit CPU affinity?

Because CPU affinity is inherited across fork().

Task 2 Questions

Q11. What is argc?

It stores the total number of command-line arguments.

Q12. What is argv?

It stores command-line arguments as strings.

Q13. What does atoi() do?

It converts a string into an integer.

Q14. Why do we create three child processes?

To perform average, minimum/maximum, and sorting independently.

Q15. Why do we use wait()?

To make the parent wait for child processes to finish.

Q16. Why can the output order change?

Because the operating system scheduler controls the execution order of independent processes.

Task 3 Questions

Q17. What is the purpose of Task 3?

To calculate Pi using multiple processes running with separate CPU affinities.

Q18. Why do we use a pipe?

To transfer partial results from child processes to the parent.

Q19. What is fd[0]?

It is the reading end of a pipe.

Q20. What is fd[1]?

It is the writing end of a pipe.

Q21. What is dx?

It represents the width of each integration interval.

Q22. Why do we divide 10 million iterations?

To distribute the calculation among multiple child processes.

Q23. Why does each child calculate partial Pi?

Because each child processes only a portion of the total iterations.

Q24. How do we obtain the final Pi?

The parent adds all the partial results received from the children.

8. Important Commands for the Practical
Compile a C program
gcc task1.c -o task1

Run a program
./task1

Run Task 2 with arguments
./task2 90 81 78 95 79 72 85

Check CPU affinity of current shell
taskset -pc $$

Display CPU information
lscpu

Check CPU affinity of a running process
taskset -p PID

Run a program on a particular CPU
taskset -c 2 ./task1


This starts the program with CPU affinity restricted to CPU 2, if permitted.

9. Final Revision: Understand These Three Flows
Task 1 Flow
Display CPUs
     |
User selects CPU
     |
Set CPU affinity
     |
Take command
     |
fork()
     |
execl()
     |
Execute command
     |
wait()

Task 2 Flow
Read command-line numbers
     |
Convert strings into integers
     |
Create three child processes
     |
Assign separate CPUs
     |
-------------------------
|           |           |
Average    Min/Max     Sorting
|           |           |
-------------------------
     |
Parent waits for children

Task 3 Flow
Find available CPUs
     |
Set total iterations = 10 million
     |
Create pipe
     |
Create child processes
     |
Assign separate CPUs
     |
Divide iterations
     |
Calculate partial Pi
     |
Send results through pipe
     |
Parent receives results
     |
Add partial results
     |
Display final Pi

10. Final Things to Remember

The entire GL-7 lab revolves around a few important concepts.

fork() creates child processes.
wait() makes the parent wait for children.
sched_setaffinity() restricts a process to selected CPUs.
CPU_ZERO() clears the CPU set.
CPU_SET() selects a CPU.
execl() executes another program.
pipe() creates a communication channel.
write() sends data.
read() receives data.
sysconf() helps find the number of online CPUs.

The most important concept:

Task 1 teaches CPU affinity and command execution.

Task 2 teaches multiprocessing through three independent calculations.

Task 3 teaches parallel computation and inter-process communication using pipes.

If you understand these three ideas, you understand the fundamental concepts covered in GL-7.