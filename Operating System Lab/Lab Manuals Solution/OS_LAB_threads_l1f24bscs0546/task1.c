// #include <stdio.h>
// #include <stdlib.h>
// #include <pthread.h>

// int *numbers;
// int count;

// double average;
// int minimum;
// int maximum;

// void *calculate_average(void *arg)
// {
//     long long sum = 0;

//     for (int i = 0; i < count; i++)
//     {
//         sum += numbers[i];
//     }

//     average = (double)sum / count;

//     return NULL;
// }

// void *calculate_minimum(void *arg)
// {
//     minimum = numbers[0];

//     for (int i = 1; i < count; i++)
//     {
//         if (numbers[i] < minimum)
//         {
//             minimum = numbers[i];
//         }
//     }

//     return NULL;
// }

// void *calculate_maximum(void *arg)
// {
//     maximum = numbers[0];

//     for (int i = 1; i < count; i++)
//     {
//         if (numbers[i] > maximum)
//         {
//             maximum = numbers[i];
//         }
//     }

//     return NULL;
// }

// int main(int argc, char *argv[])
// {
//     if (argc < 2)
//     {
//         printf("Usage: %s num1 num2 num3 ...\n", argv[0]);
//         return 1;
//     }

//     count = argc - 1;

//     numbers = malloc((size_t)count * sizeof(int));

//     if (numbers == NULL)
//     {
//         perror("malloc");
//         return 1;
//     }

//     for (int i = 0; i < count; i++)
//     {
//         char *end;
//         long value = strtol(argv[i + 1], &end, 10);

//         if (*end != '\0' || value < -2147483648L ||
//             value > 2147483647L)
//         {
//             printf("Invalid number: %s\n", argv[i + 1]);
//             free(numbers);
//             return 1;
//         }

//         numbers[i] = (int)value;
//     }

//     pthread_t t1, t2, t3;

//     if (pthread_create(&t1, NULL, calculate_average, NULL) != 0)
//     {
//         fprintf(stderr, "Failed to create average thread\n");
//         free(numbers);
//         return 1;
//     }

//     if (pthread_create(&t2, NULL, calculate_minimum, NULL) != 0)
//     {
//         fprintf(stderr, "Failed to create minimum thread\n");
//         pthread_join(t1, NULL);
//         free(numbers);
//         return 1;
//     }

//     if (pthread_create(&t3, NULL, calculate_maximum, NULL) != 0)
//     {
//         fprintf(stderr, "Failed to create maximum thread\n");
//         pthread_join(t1, NULL);
//         pthread_join(t2, NULL);
//         free(numbers);
//         return 1;
//     }

//     pthread_join(t1, NULL);
//     pthread_join(t2, NULL);
//     pthread_join(t3, NULL);
    
//     printf("The average value is %.2f\n", average);
//     printf("The minimum value is %d\n", minimum);
//     printf("The maximum value is %d\n", maximum);

//     free(numbers);

//     return 0;
// }



#include <stdio.h>
#include <stdlib.h>
#include <pthread.h>

int* numbers;
int count;

int max_num;

int min_num;

void* find_max(void* args) {
    max_num = numbers[0];

    for (int i = 1; i < count; i++) {
        if (numbers[i] > max_num) {
            max_num = numbers[i];
        }
    }

    return NULL;
}


void* find_min(void* args) {
    min_num = numbers[0];

    for (int i = 1; i < count; i++) {
        if (numbers[i] < min_num) {
            min_num = numbers[i];
        }
    }

    return NULL;
}




int main(int argc, char* argv[]) {
    if (argc < 2) {
        perror("Invalid args");
        return -1;
    }

    count = argc - 1;

    numbers = malloc(count * sizeof(int));

    for (int i = 0; i < count; i++) {
        numbers[i] = atoi(argv[i+1]);
    }

    pthread_t t1, t2;

    pthread_create(&t1, NULL, find_max, NULL);
    pthread_create(&t2, NULL, find_min, NULL);


    
    pthread_join(t1, NULL);
    pthread_join(t2, NULL);

    printf("Max: %d\n", max_num);
    printf("Min: %d\n", min_num);

}