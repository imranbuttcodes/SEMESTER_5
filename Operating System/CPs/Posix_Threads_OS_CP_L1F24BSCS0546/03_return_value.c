#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>
 
void *sum_array(void *arg) {
    int *a = arg;             // Shared input data.
    int *result = malloc(sizeof *result);
    if (!result) return NULL;
    *result = 0;
    for (int i = 0; i < 5; i++) *result += a[i];
    return result;            // Return heap address.
}
 
int main(void) {
    int a[5] = {3, 5, 7, 9, 11};
    pthread_t t; 
    void *out = NULL;
    if (pthread_create(&t, NULL, sum_array, a)) return 1;
    pthread_join(t, &out);    // Collect result pointer.
    if (!out) return 1;
    printf("Sum = %d\n", *(int *)out);
    free(out);                // Parent releases memory.
    return 0;
}