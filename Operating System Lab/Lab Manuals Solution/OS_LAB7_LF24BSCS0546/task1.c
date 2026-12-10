#define _GNU_SOURCE 
#include <stdio.h> 
#include <stdlib.h> 
#include <unistd.h> 
#include <sched.h> 
#include <string.h> 
#include <sys/wait.h>

int main() { 
    int cpus, choice; 
    cpu_set_t set; 
    char command[100];

cpus = sysconf(_SC_NPROCESSORS_ONLN);

printf("Available CPUs: %d\n", cpus);

for(int i = 0; i < cpus; i++)
    printf("CPU %d\n", i);

printf("Select CPU: ");
scanf("%d", &choice);
getchar();

if(choice < 0 || choice >= cpus)
{
    printf("Invalid CPU!\n");
    return 1;
}

CPU_ZERO(&set);
CPU_SET(choice, &set);

if(sched_setaffinity(0, sizeof(set), &set) == -1)
{
    perror("Affinity error");
    return 1;
}

printf("CPU %d selected successfully!\n", choice);

while(1)
{
    printf("CPU-%d> ", choice);

    if(fgets(command, sizeof(command), stdin) == NULL)
        break;

    command[strcspn(command, "\n")] = '\0';

    if(strcmp(command, "exit") == 0)
        break;

    if(strlen(command) == 0)
        continue;

    if(fork() == 0)
    {
        execl("/bin/sh", "sh", "-c", command, NULL);
        perror("Command failed");
        exit(1);
    }
    else
    {
        wait(NULL);
    }
}

return 0;


}