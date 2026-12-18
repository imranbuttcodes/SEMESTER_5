#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <pthread.h>
#include <stdatomic.h>

typedef struct
{
    const char *data;
    const char *pattern;

    size_t file_size;
    size_t pattern_size;

    size_t start;
    size_t end;

} ThreadData;

atomic_bool found = ATOMIC_VAR_INIT(0);

pthread_mutex_t result_lock;

size_t result_position = 0;

void *search_file(void *arg)
{
    ThreadData *data = (ThreadData *)arg;

    for (size_t i = data->start; i < data->end; i++)
    {
        if (atomic_load(&found))
        {
            break;
        }

        if (memcmp(
            data->data + i,
            data->pattern,
            data->pattern_size
        ) == 0)
        {
            pthread_mutex_lock(&result_lock);

            if (!atomic_load(&found))
            {
                result_position = i;
                atomic_store(&found, 1);
            }

            pthread_mutex_unlock(&result_lock);

            break;
        }
    }

    return NULL;
}

int main(int argc, char *argv[])
{
    if (argc != 4)
    {
        printf("Usage: %s <filename> <N> <string>\n", argv[0]);
        return 1;
    }

    char *end;
    long n = strtol(argv[2], &end, 10);

    if (*end != '\0' || n <= 0)
    {
        printf("Invalid number of threads\n");
        return 1;
    }

    FILE *fp = fopen(argv[1], "rb");

    if (fp == NULL)
    {
        perror("File opening failed");
        return 1;
    }

    if (fseek(fp, 0, SEEK_END) != 0)
    {
        perror("fseek");
        fclose(fp);
        return 1;
    }

    long file_length = ftell(fp);

    if (file_length < 0)
    {
        perror("ftell");
        fclose(fp);
        return 1;
    }

    if (fseek(fp, 0, SEEK_SET) != 0)
    {
        perror("fseek");
        fclose(fp);
        return 1;
    }

    size_t file_size = (size_t)file_length;
    size_t pattern_size = strlen(argv[3]);

    if (pattern_size == 0)
    {
        printf("Search string cannot be empty\n");
        fclose(fp);
        return 1;
    }

    char *buffer = malloc(file_size + 1);

    if (buffer == NULL)
    {
        perror("malloc");
        fclose(fp);
        return 1;
    }

    size_t bytes_read = fread(buffer, 1, file_size, fp);

    if (bytes_read != file_size)
    {
        fprintf(stderr, "File reading failed\n");
        free(buffer);
        fclose(fp);
        return 1;
    }

    buffer[file_size] = '\0';

    fclose(fp);

    if (pattern_size > file_size)
    {
        printf("String not found\n");
        free(buffer);
        return 0;
    }

    size_t positions = file_size - pattern_size + 1;

    if ((unsigned long)n > positions)
    {
        printf("Number of threads cannot exceed search positions\n");
        free(buffer);
        return 1;
    }

    pthread_t *threads = malloc((size_t)n * sizeof(pthread_t));
    ThreadData *args = malloc((size_t)n * sizeof(ThreadData));

    if (threads == NULL || args == NULL)
    {
        perror("malloc");
        free(threads);
        free(args);
        free(buffer);
        return 1;
    }

    if (pthread_mutex_init(&result_lock, NULL) != 0)
    {
        fprintf(stderr, "Mutex initialization failed\n");
        free(threads);
        free(args);
        free(buffer);
        return 1;
    }

    size_t chunk = positions / (size_t)n;
    size_t remainder = positions % (size_t)n;

    size_t start = 0;
    int created = 0;

    for (long i = 0; i < n; i++)
    {
        size_t length = chunk + ((size_t)i < remainder ? 1 : 0);

        args[i].data = buffer;
        args[i].pattern = argv[3];
        args[i].file_size = file_size;
        args[i].pattern_size = pattern_size;

        args[i].start = start;
        args[i].end = start + length;

        start += length;

        int rc = pthread_create(
            &threads[i],
            NULL,
            search_file,
            &args[i]
        );

        if (rc != 0)
        {
            fprintf(stderr, "Thread creation failed: %d\n", rc);
            break;
        }

        created++;
    }

    for (int i = 0; i < created; i++)
    {
        pthread_join(threads[i], NULL);
    }

    if (created == n && atomic_load(&found))
    {
        size_t line = 1;
        size_t column = 1;

        for (size_t i = 0; i < result_position; i++)
        {
            if (buffer[i] == '\n')
            {
                line++;
                column = 1;
            }
            else
            {
                column++;
            }
        }

        printf("String found!\n");
        printf("Line: %zu\n", line);
        printf("Column: %zu\n", column);
    }
    else if (created == n)
    {
        printf("String not found\n");
    }

    pthread_mutex_destroy(&result_lock);

    free(threads);
    free(args);
    free(buffer);

    return created == n ? 0 : 1;
}
