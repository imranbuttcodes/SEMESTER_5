#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>

#define MIN_TERMS 100000

pthread_mutex_t lock;

double pi = 0.0;

long long total_terms;
int num_threads;

void *calculate_pi(void *arg)
{
    long id = *(long *)arg;

    long long terms_per_thread = total_terms / num_threads;

    long long start = id * terms_per_thread;
    long long end = start + terms_per_thread;

    double local_sum = 0.0;

    for (long long i = start; i < end; i++)
    {
        if (i % 2 == 0)
        {
            local_sum += 1.0 / (2.0 * i + 1.0);
        }
        else
        {
            local_sum -= 1.0 / (2.0 * i + 1.0);
        }
    }

    pthread_mutex_lock(&lock);

    pi += local_sum;

    pthread_mutex_unlock(&lock);

    return NULL;
}

int main(int argc, char *argv[])
{
    if (argc != 3)
    {
        printf("Usage: %s <number_of_threads> <n>\n", argv[0]);
        return 1;
    }

    char *end1;
    char *end2;

    long threads = strtol(argv[1], &end1, 10);
    long long n = strtoll(argv[2], &end2, 10);

    if (*end1 != '\0' || *end2 != '\0' ||
        threads <= 0 || n <= MIN_TERMS ||
        n % threads != 0)
    {
        printf("Invalid arguments.\n");
        printf("Threads must be positive.\n");
        printf("n must be greater than 100000.\n");
        printf("n must be divisible by the number of threads.\n");
        return 1;
    }

    num_threads = (int)threads;
    total_terms = n;

    pthread_t *tid = malloc((size_t)num_threads * sizeof(pthread_t));
    long *ids = malloc((size_t)num_threads * sizeof(long));

    if (tid == NULL || ids == NULL)
    {
        perror("malloc");
        free(tid);
        free(ids);
        return 1;
    }

    if (pthread_mutex_init(&lock, NULL) != 0)
    {
        fprintf(stderr, "Mutex initialization failed\n");
        free(tid);
        free(ids);
        return 1;
    }

    int created = 0;

    for (int i = 0; i < num_threads; i++)
    {
        ids[i] = i;

        int rc = pthread_create(
            &tid[i],
            NULL,
            calculate_pi,
            &ids[i]
        );

        if (rc != 0)
        {
            fprintf(stderr, "Thread creation failed: %d\n", rc);
            break;
        }

        created++;
    }

    for (int i = 0; i < created; i++)
    {
        pthread_join(tid[i], NULL);
    }

    if (created == num_threads)
    {
        pi *= 4.0;

        printf("Estimated value of PI = %.15f\n", pi);
    }

    pthread_mutex_destroy(&lock);

    free(tid);
    free(ids);

    return created == num_threads ? 0 : 1;
}
