#include <stdio.h>
#include <pthread.h>

void *worker(void *arg)
{
    printf("Thread is running\n");

    return NULL;
}

int main()
{
    pthread_t t1;
    pthread_attr_t attr;

    size_t stacksize;

    pthread_attr_init(&attr);

    pthread_attr_getstacksize(&attr, &stacksize);

    printf("Default stack: %zu bytes\n", stacksize);

    pthread_attr_setstacksize(&attr, 16 * 1024 * 1024);

    pthread_attr_getstacksize(&attr, &stacksize);

    printf("New stack: %zu bytes\n", stacksize);

    pthread_create(&t1, &attr, worker, NULL);

    pthread_join(t1, NULL);

    pthread_attr_destroy(&attr);

    return 0;
}