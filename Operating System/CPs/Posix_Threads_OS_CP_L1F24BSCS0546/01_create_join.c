#include <stdio.h>
#include <pthread.h>
 
// Entry function executed by the new thread.
void *worker(void *arg) {
    (void)arg;  // Argument is unused.
    printf("Hello from worker\n");
    return NULL; // Terminate this thread.
}
 
int main(void) {
    pthread_t tid;  // Holds the new thread ID.
    // Start worker; no attributes or argument.
    int rc = pthread_create(&tid, NULL, worker, NULL);
    if (rc != 0) return 1;
    // Wait so main does not exit too early.
    pthread_join(tid, NULL);
    printf("Worker completed\n");
    return 0;
}