#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>

void *add(void *arg)
{
    int *numbers = (int *)arg;

    int *result = malloc(sizeof(int));

    if (result == NULL)
        return NULL;

    *result = numbers[0] + numbers[1];

    return result;
}

int main()
{
    pthread_t t1;

    int numbers[] = {10, 20};

    void *ret;

    pthread_create(&t1, NULL, add, numbers);

    pthread_join(t1, &ret);

    if (ret != NULL)
    {
        printf("Sum = %d\n", *((int *)ret));

        free(ret);
    }
    pthread_setcancelstate(PTHREAD_CANCEL_ENABLE, PTHREAD_CANCEL_DISABLE)
    return 0;
}