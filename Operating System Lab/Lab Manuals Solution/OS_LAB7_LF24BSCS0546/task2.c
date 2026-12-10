#define _GNU_SOURCE 
#include <stdio.h> 
#include <stdlib.h> 
#include <unistd.h> 
#include <sched.h> 
#include <sys/wait.h>

int main(int argc, char *argv[]) { 
    int n = argc - 1;

if(n < 1)
{
    printf("Please enter numbers!\n");
    return 1;
}

int a[n];

for(int i = 0; i < n; i++)
    a[i] = atoi(argv[i + 1]);

int cpus = sysconf(_SC_NPROCESSORS_ONLN);

if(cpus < 3)
{
    printf("At least 3 CPUs are required!\n");
    return 1;
}

for(int j = 0; j < 3; j++)
{
    pid_t pid = fork();

    if(pid == 0)
    {
        cpu_set_t set;

        CPU_ZERO(&set);
        CPU_SET(j, &set);

        if(sched_setaffinity(0, sizeof(set), &set) == -1)
        {
            perror("Affinity error");
            exit(1);
        }

        if(j == 0)
        {
            int sum = 0;

            for(int i = 0; i < n; i++)
                sum += a[i];

            printf("Average = %.2f\n", (float)sum / n);
        }

        else if(j == 1)
        {
            int min = a[0];
            int max = a[0];

            for(int i = 1; i < n; i++)
            {
                if(a[i] < min)
                    min = a[i];

                if(a[i] > max)
                    max = a[i];
            }

            printf("Minimum = %d\n", min);
            printf("Maximum = %d\n", max);
        }

        else
        {
            for(int i = 0; i < n; i++)
            {
                for(int k = i + 1; k < n; k++)
                {
                    if(a[i] > a[k])
                    {
                        int temp = a[i];
                        a[i] = a[k];
                        a[k] = temp;
                    }
                }
            }

            printf("Sorted List: ");

            for(int i = 0; i < n; i++)
                printf("%d ", a[i]);

            printf("\n");
        }

        exit(0);
    }

    else if(pid < 0)
    {
        perror("Fork failed");
        return 1;
    }
}

for(int i = 0; i < 3; i++)
    wait(NULL);

return 0;


}