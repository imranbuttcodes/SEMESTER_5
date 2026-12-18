#include <stdio.h>
#include <unistd.h>
#include <pthread.h>

void *worker(void *arg)
{
    pthread_setcanceltype(
        PTHREAD_CANCEL_DEFERRED, NULL
    );

    while (1)
    {
        printf("Thread is working\n");

        sleep(1);

        pthread_testcancel();
    }

    return NULL;
}

int main()
{
    pthread_t t1;

    pthread_create(&t1, NULL, worker, NULL);

    sleep(5);

    pthread_cancel(t1);

    pthread_join(t1, NULL);

    printf("Thread cancelled\n");

    return 0;
}