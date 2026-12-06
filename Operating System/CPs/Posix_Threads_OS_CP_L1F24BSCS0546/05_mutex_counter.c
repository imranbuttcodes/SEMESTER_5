#include <stdio.h>
#include <pthread.h>
 
long counter = 0;
pthread_mutex_t lock = PTHREAD_MUTEX_INITIALIZER;
 
void *increment(void *arg) {
    (void)arg;
    for (int i = 0; i < 100000; i++) {
        pthread_mutex_lock(&lock); // Enter CS.
        counter++;                // Protected update.
        pthread_mutex_unlock(&lock); // Leave CS.
    }
    return NULL;
}
 
int main(void) {
    pthread_t a, b;
    pthread_create(&a, NULL, increment, NULL);
    pthread_create(&b, NULL, increment, NULL);
    pthread_join(a, NULL); pthread_join(b, NULL);
    printf("Counter = %ld\n", counter);
    pthread_mutex_destroy(&lock);
    return 0;
}