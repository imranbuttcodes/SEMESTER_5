#include <stdio.h>
#include <pthread.h>
 
// A stable argument object is passed by address.
struct Args { 
    int id;
    int number; 
};
 
void *square(void *ptr) {
    struct Args *a = ptr; // Recover the type.
    printf("Thread %d: %d squared = %d\n",
           a->id, a->number, a->number*a->number);
    return NULL;
}
 
int main(void) {
    pthread_t tid[2];
    struct Args args[2] = {{1, 4}, {2, 7}};
    for (int i = 0; i < 2; i++)
        pthread_create(&tid[i], NULL, square, &args[i]);
    for (int i = 0; i < 2; i++)
        pthread_join(tid[i], NULL);
    return 0;
}