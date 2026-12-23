
// #include <stdio.h>
// #include <stdlib.h>
// #include <pthread.h>

// int count;

// pthread_mutex_t lock;


// void* increament(void* args) {
//     for (int i = 0; i < 100000; i++) {
//         pthread_mutex_lock(&lock);
//         count++;
//         pthread_mutex_unlock(&lock);
//     }

//     return NULL;
// }


// void* decreament(void* args) {
//     for (int i = 0; i < 100000; i++) {
//         pthread_mutex_lock(&lock);
//         count--;
//         pthread_mutex_unlock(&lock);
//     }

//     return NULL;
// }




// int main() {

//     pthread_t t1, t2;

//     pthread_create(&t1, NULL, increament, NULL);
//     pthread_create(&t2, NULL, decreament, NULL);


    
//     pthread_join(t1, NULL);
//     pthread_join(t2, NULL);

//     printf("Count: %d\n", count);

// }

#include <stdio.h>
#include <string.h>

int main(void) {
    const char *text = "one two three";
    const char *hit = strstr(text, "two");

    
    if (hit) {
        printf("Found at index %td: %s\n", hit - text, hit);
    }
    return 0;
}
