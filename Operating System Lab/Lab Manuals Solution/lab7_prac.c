// #define _GNU_SOURCE
// #include <stdio.h>
// #include <sys/sysinfo.h>
// #include <sched.h>
// #include <unistd.h>
// int main()
// {
//     // int configured = get_nprocs_conf();
//     // int available = get_nprocs();

//     // printf("Configured CPUs: %d\n", configured);
//     // printf("Available CPUs: %d\n", available);
//     // printf("cpu where the calling thread is currently running: %d\n", sched_getcpu());


//     // cpu_set_t mask;
//     // CPU_SET(2, &mask);
//     // // CPU_ZERO(&mask);
//     // // CPU_CLR(2, &mask);


//     cpu_set_t mask;

//     int n = get_nprocs_conf();

//     printf("COnfigured CPUS: %d\n", n);
//     long cpus = sysconf(_SC_NPROCESSORS_ONLN);

//     printf("Available CPUs: %ld\n", cpus);
//     // for (int i = 0; i <=n; i++) {
//     //     printf("cpu %d = %d\n", i, CPU_ISSET(i, &mask));
//     // }

//     // printf("Current CPU: %d\n", sched_getcpu());


//     return 0;
// }

#define _GNU_SOURCE
#include <stdio.h>
#include <unistd.h>
#include <sys/sysinfo.h>
#include <sched.h>
#include <sys/wait.h>
#include <stdlib.h>

int main(int argc, char* argv[]) {
    int n = argc - 1;
    
    if (n < 2) {
        return 0;
    }

    int a[n];

    for(int i = 0; i < n; i++){
        a[i] = atoi(argv[i + 1]);
    }

    pid_t child1 = fork();

    if (child1 == 0) {
        cpu_set_t set;
        CPU_ZERO(&set);
        CPU_SET(0, &set);
        if (sched_setaffinity(0, sizeof(set), &set) == -1) {
            perror("Couldn't set cpu 0\n");
            return -1;
        }

        int sum = 0;
        for (int i = 0; i < n; i++)
        {
            sum += a[i];
        }


        printf("Avg: %d\n", sum/n);

        exit(0);

    }

    pid_t child2 = fork();

    if (child2 == 0) {
        cpu_set_t set;
        CPU_ZERO(&set);
        CPU_SET(1, &set);
        if (sched_setaffinity(0, sizeof(set), &set) == -1) {
            perror("Couldn't set cpu 1\n");
            return -1;
        }

        int min = a[0];
        int max = a[0];
        for (int i = 0; i < n; i++)
        {
            if (a[i] < min)  min = a[i];

            if (a[i] > max)  max = a[i];
        }


        printf("MAX: %d\n", max);
        printf("MIN: %d\n", min);

        exit(0);

    }

    waitpid(child1, NULL, 0);
    waitpid(child2, NULL, 0);
    printf("I's the  Parent\n");

    
    return 0;
}