#define _GNU_SOURCE 
#include <stdio.h> 
#include <stdlib.h> 
#include <unistd.h> 
#include <sched.h> 
#include <sys/wait.h>

int main() { 
    long int nsteps = 10000000; 
    int cpus = sysconf(_SC_NPROCESSORS_ONLN);

double dx = 1.0 / nsteps;
double pi = 0.0;

int fd[2];
pipe(fd);

printf("Available CPUs: %d\n", cpus);

for(int j = 0; j < cpus; j++)
{
    if(fork() == 0)
    {
        close(fd[0]);

        cpu_set_t set;
        CPU_ZERO(&set);
        CPU_SET(j, &set);

        if(sched_setaffinity(0, sizeof(set), &set) == -1)
        {
            perror("Affinity error");
            exit(1);
        }

        long int start = j * (nsteps / cpus);
        long int end;

        if(j == cpus - 1)
            end = nsteps;
        else
            end = (j + 1) * (nsteps / cpus);

        double sum = 0.0;

        for(long int i = start; i < end; i++)
        {
            double x = (i + 0.5) * dx;
            sum += 4.0 / (1.0 + x * x);
        }

        double result = sum * dx;

        write(fd[1], &result, sizeof(result));

        close(fd[1]);
        exit(0);
    }
}

close(fd[1]);

for(int i = 0; i < cpus; i++)
{
    double result;

    read(fd[0], &result, sizeof(result));
    pi += result;
}

for(int i = 0; i < cpus; i++)
    wait(NULL);

close(fd[0]);

printf("Final value of PI = %.12f\n", pi);

return 0;


}