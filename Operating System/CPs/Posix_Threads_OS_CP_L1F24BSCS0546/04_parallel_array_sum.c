#include <stdio.h>
#include <pthread.h>
 
struct Part { const int *a; int begin, end; long sum; };
 
void *partial_sum(void *ptr) {
    struct Part *p = ptr;
    p->sum = 0;              // Own result field.
    for (int i = p->begin; i < p->end; ++i)
        p->sum += p->a[i];
    return NULL;
}
 
int main(void) {
    int a[20]; 
    for (int i=0;i<20;i++) a[i]=i+1;
    struct Part p[2] = {{a,0,10,0},{a,10,20,0}};
    pthread_t t[2];
    for (int i=0;i<2;i++)
        pthread_create(&t[i], NULL, partial_sum, &p[i]);
    for (int i=0;i<2;i++) pthread_join(t[i], NULL);
    printf("Total = %ld\n", p[0].sum+p[1].sum);
    return 0;
}