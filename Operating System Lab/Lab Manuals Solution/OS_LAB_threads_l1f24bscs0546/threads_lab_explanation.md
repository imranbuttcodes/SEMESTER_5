Bro, don't worry 😂❤️. You submitted the lab, so now let's focus on making sure you actually understand it.

I don't want to throw another 300 lines of C code at you. We'll understand the concepts first, then connect them to your three tasks.

I'll teach you as if we're sitting together in your OS lab.

Part 1: What exactly are we learning?

Your entire lab is about Multithreading in C using Pthreads.

First, understand this:

Imagine you're running a restaurant.

There are three jobs:

- Employee 1 takes orders.
- Employee 2 prepares food.
- Employee 3 delivers food.

Instead of making one employee do everything, you divide the work.

That's the basic idea of multithreading.

In programming:

- Process = Restaurant.
- Thread = Employee.
- Multiple threads = Multiple employees working on different tasks.

What is a thread?

A thread is an independent flow of execution inside a process.

For example:

c

int main()
{
    printf("Task 1\n");
    printf("Task 2\n");
    printf("Task 3\n");

    return 0;
}


This program has one thread: the main thread.

It executes:

text

Task 1
  |
Task 2
  |
Task 3


Now imagine creating two additional threads.

text

             PROCESS
                |
        -----------------
        |       |       |
      Main    Thread1  Thread2
        |       |       |
      Task A  Task B  Task C


Now different tasks can execute concurrently.

Part 2: How do we create threads in C?

We use a library called Pthreads.

Include it:

c

#include <pthread.h>


There are two functions you MUST understand first.

1. pthread_create()

This function creates a new thread.

Syntax:

c

pthread_create(&thread, NULL, function, argument);


Let's understand the parameters.

Parameter | Meaning
&thread | Stores the new thread's ID
NULL | Default thread attributes
function | Function the thread will execute
argument | Argument passed to that function

Example:

c

#include <stdio.h>
#include <pthread.h>

void* myFunction(void* arg)
{
    printf("Hello from child thread!\n");

    return NULL;
}

int main()
{
    pthread_t t1;

    pthread_create(&t1, NULL, myFunction, NULL);

    printf("Hello from main thread!\n");

    return 0;
}


Here:

c

pthread_t t1;


Creates a variable to store the thread identifier.

And:

c

pthread_create(&t1, NULL, myFunction, NULL);


Creates a new thread that executes myFunction().

Remember: The main thread and child thread can execute concurrently.

2. pthread_join()

This function makes one thread wait for another thread to finish.

Example:

c

pthread_join(t1, NULL);


Meaning:

"Main thread, don't continue until thread t1 finishes."

Look at the difference:

Without join:

c

pthread_create(&t1, NULL, myFunction, NULL);

printf("Main finished\n");


Main doesn't wait for the child thread.

With join:

c

pthread_create(&t1, NULL, myFunction, NULL);

pthread_join(t1, NULL);

printf("Main finished\n");


Main waits until the child finishes.

Important: Both pthread_create() and pthread_join() return:

- 0 = Success.
- Non-zero = Error code.

Part 3: Passing arguments to threads

This is where your lab starts getting interesting.

Look at this function:

c

void* myFunction(void* arg)
{
    int num = *(int*)arg;

    printf("%d\n", num);

    return NULL;
}


Why is the argument void*?

Because void* is a generic pointer. It can hold the address of different data types.

Let's pass an integer.

c

#include <stdio.h>
#include <pthread.h>

void* myFunction(void* arg)
{
    int num = *(int*)arg;

    printf("Received: %d\n", num);

    return NULL;
}

int main()
{
    pthread_t t1;

    int x = 100;

    pthread_create(&t1, NULL, myFunction, &x);

    pthread_join(t1, NULL);

    return 0;
}


Output:

text

Received: 100


Understand these two expressions:

c

&x


Means: address of x.

c

*(int*)arg


Means:

1. Convert the generic pointer into an integer pointer.
2. Dereference it.
3. Get the actual integer value.

This is called passing arguments by address.

Part 4: Returning values from threads

Remember your lab's code?

c

int* retval1 = malloc(sizeof(int));


Let's understand why.

Suppose a thread calculates:

text

10 + 20 = 30


How does it return 30 to the main thread?

We dynamically allocate memory:

c

void* add(void* arg)
{
    int* result = malloc(sizeof(int));

    *result = 30;

    return result;
}


Now the main thread collects it:

c

void* retval;

pthread_join(t1, &retval);


And accesses the value:

c

printf("%d\n", *(int*)retval);


Output:

text

30


Visual representation:

text

         CHILD THREAD
              |
       malloc(sizeof(int))
              |
          +-------+
          |  30   |
          +-------+
              ^
              |
           result
              |
          return result
              |
              v
         MAIN THREAD
              |
         pthread_join()
              |
            retval
              |
         *(int*)retval
              |
              v
              30


Don't forget:

c

free(retval);


After you're finished using the allocated memory.

Part 5: What is a Mutex?

This is probably the most important concept in your second lab task.

Imagine two threads accessing the same variable.

c

int counter = 0;


Thread 1:

c

counter++;


Thread 2:

c

counter++;


You expect:

text

counter = 2


But both threads might read the old value before either writes its update.

This is called a Race Condition.

Solution: Mutex

Mutex means mutual exclusion.

It ensures that only one thread at a time enters a protected section of code.

Three important functions:

c

pthread_mutex_init(&lock, NULL);


Initializes the mutex.

c

pthread_mutex_lock(&lock);


Locks the critical section.

c

pthread_mutex_unlock(&lock);


Unlocks the critical section.

Example:

c

#include <stdio.h>
#include <pthread.h>

int counter = 0;

pthread_mutex_t lock;

void* increment(void* arg)
{
    pthread_mutex_lock(&lock);

    counter++;

    pthread_mutex_unlock(&lock);

    return NULL;
}

int main()
{
    pthread_t t1, t2;

    pthread_mutex_init(&lock, NULL);

    pthread_create(&t1, NULL, increment, NULL);
    pthread_create(&t2, NULL, increment, NULL);

    pthread_join(t1, NULL);
    pthread_join(t2, NULL);

    printf("Counter = %d\n", counter);

    pthread_mutex_destroy(&lock);

    return 0;
}


Output:

text

Counter = 2


The mutex protects the shared variable.

Remember this sequence:

text

LOCK
  |
Critical Section
  |
UNLOCK


Part 6: Now let's connect everything to your three lab tasks

This is where everything starts making sense.

Task 1: Average, Minimum and Maximum

You have numbers:

text

90 81 78 95 79 72 85


You need three threads.

text

             MAIN THREAD
                  |
         ---------------------
         |         |         |
      Thread 1  Thread 2  Thread 3
         |         |         |
      Average    Minimum   Maximum


Each thread does a different calculation.

For example:

Thread 1:

Average = \frac{90+81+78+95+79+72+85}{7}

Thread 2:

text

Minimum = 72


Thread 3:

text

Maximum = 95


Main waits for all three threads using pthread_join().

Concepts tested: Creating multiple threads, shared variables, joining threads.

Task 2: Calculate Pi using Mutex

The formula:

\pi = 4(1-\frac13+\frac15-\frac17+\cdots)

Suppose you have four threads.

Instead of one thread calculating all the terms, divide the work:

text

Thread 1: First 250,000 terms
Thread 2: Next 250,000 terms
Thread 3: Next 250,000 terms
Thread 4: Last 250,000 terms


Each thread calculates its own partial sum.

Then they add their results to a shared variable:

c

pi += local_sum;


But this shared variable can cause a race condition.

Therefore:

c

pthread_mutex_lock(&lock);

pi += local_sum;

pthread_mutex_unlock(&lock);


Concepts tested: Workload distribution, shared memory, race conditions, mutex.

Task 3: Search a File Using N Threads

Suppose your file contains:

text

Hello UCP
Operating Systems
Learning Threads in C


You want to search for:

text

Threads


Using four threads.

Divide the file into sections:

text

Thread 1: Section 1
Thread 2: Section 2
Thread 3: Section 3
Thread 4: Section 4


If one thread finds the string:

text

String found!
Line: 3
Column: 10


The other threads should stop searching.

For that, we use a shared flag.

c

atomic_bool found = 0;


When a thread finds the string:

c

atomic_store(&found, 1);


Other threads check:

c

if (atomic_load(&found))
{
    break;
}


This is cooperative cancellation.

Concepts tested: File handling, multiple threads, atomic variables, mutex, workload distribution.

Part 7: Two more topics from your lab

Your instructor also included thread cancellation and thread attributes.

A. Thread cancellation

Suppose you have a thread running an infinite loop.

You want to stop it.

Use:

c

pthread_cancel(t1);


This sends a cancellation request.

There are two cancellation types:

Type | Meaning
PTHREAD_CANCEL_ASYNCHRONOUS | Can cancel the thread at almost any time
PTHREAD_CANCEL_DEFERRED | Cancels at a cancellation point

Deferred cancellation is the default and is generally safer.

You can explicitly create a cancellation point:

c

pthread_testcancel();


B. Thread attributes

Attributes allow us to configure how a thread is created.

For example, its stack size.

First:

c

pthread_attr_t attr;


Initialize:

c

pthread_attr_init(&attr);


Set stack size:

c

pthread_attr_setstacksize(&attr, 16 * 1024 * 1024);


Create the thread using those attributes:

c

pthread_create(&t1, &attr, myFunction, NULL);


Destroy the attributes object when finished:

c

pthread_attr_destroy(&attr);


Your entire lab in one table

Function | Purpose
pthread_create() | Create a thread
pthread_join() | Wait for a thread
pthread_exit() | Terminate calling thread
pthread_self() | Get current thread ID
pthread_cancel() | Request thread cancellation
pthread_testcancel() | Test for pending cancellation
pthread_mutex_init() | Initialize mutex
pthread_mutex_lock() | Lock mutex
pthread_mutex_unlock() | Unlock mutex
pthread_mutex_destroy() | Destroy mutex
pthread_attr_init() | Initialize thread attributes
pthread_attr_destroy() | Destroy thread attributes
pthread_attr_setstacksize() | Set stack size
pthread_attr_getstacksize() | Get stack size

Let's see if you've actually understood it!

I want to teach you interactively rather than make you memorize everything.

Answer these five questions. Don't worry about getting them wrong.

Q1. What is the difference between a process and a thread?

Q2. What happens when we execute:

c

pthread_create(&t1, NULL, myFunction, NULL);


Q3. Why do we use pthread_join()?

Q4. Suppose two threads increment the same global variable. What problem can occur, and how does a mutex solve it?

Q5. In Task 2, why do we divide the Pi calculation among multiple threads instead of letting one thread calculate everything?

Once you answer these, we'll work through actual C code together. My goal is that you can write these programs yourself rather than just understand the submitted solutions. ❤️