# Project 1: Mini Shell with Pipes, Redirection, and CPU Pinning

**Course:** CSCS3551 — Operating Systems (Lab)  
**Institution:** University of Central Punjab (FOIT)  
**Weightage:** 20 Marks (20% of Lab Grade)  
**Group Size:** 3 Students  
**Timeline:** 2 Weeks  

---

## 1. Project Overview

We are building a **multi-process, multi-threaded Unix/Linux Command-Line Shell in C** that executes Linux commands, supports multi-stage pipelines and file redirection, manages background jobs using a synchronized monitor thread, and allows the user to pin commands or the shell itself to specific CPU cores.

This document is the **single source of truth** for our team. It defines:
- What the project must do (mandatory & project-specific requirements)
- The repository and code architecture
- The shared C interfaces (`shell.h`) so all 3 members can develop in parallel
- Each member's exact module ownership, deliverables, and viva scope
- Integration, testing, Git workflow, and report requirements

---

## 2. Mandatory Technical Requirements

Every rule below is strictly checked during the demo, code review, and viva:

1. **Language & Build:** C on Ubuntu/Linux (WSL is acceptable). Must compile cleanly with `gcc -Wall -Wextra` (**zero warnings**) via a `Makefile`.
2. **Processes & IPC:** Use `fork()`, `wait()`/`waitpid()`, and `pipe()`. **No zombie processes** may be left behind.
3. **Threads & Synchronization:** Use POSIX threads (`pthread`), a mutex (`pthread_mutex_t`), and POSIX semaphores (`semaphore.h`). **No busy waiting** and **no race conditions** on shared data.
4. **CPU Affinity:** Use `sched_setaffinity()` to pin processes/threads, `sched_getcpu()` to print the active CPU, and `get_nprocs()` to adapt dynamically to the host machine (**never hard-code CPU counts**).
5. **Robustness:** Check the return value of **every system call** (`fork`, `pipe`, `dup2`, `open`, `execvp`, `pthread_create`, `sem_init`, etc.), validate all user input, and free/close all resources (file descriptors, mutexes, semaphores, heap memory).
6. **CLI Output:** Clear prompt and readable status messages showing PID, thread ID, and CPU number where relevant.
7. **Testing:** At least **5 documented test cases**, including:
   - A **stress test** with a large workload
   - A **no-synchronization test** demonstrating what happens when mutex/semaphore protection is removed (e.g., race conditions on the background job table).

---

## 3. Required Shell Features

- **Built-in Commands:**
  - `cd <dir>` — Change working directory (handle missing arg / invalid path).
  - `exit` — Cleanly terminate the shell (destroy mutex/semaphore, free memory, wait for/clean up background jobs).
  - `history` — Display previously executed commands.
  - `cpu <N> <command> [args...]` — Run a command pinned to CPU core `N`.
  - `cpu <N>` (Task 1 lab behavior) — Select CPU `N` as the active CPU for subsequent commands run in the shell.
  - `cpus` — Show total available CPU count (`get_nprocs()`) and the CPU affinity of the shell or a given PID (`cpus [pid]`).
- **Pipelines + Redirection:**
  - Support at least **3 commands in one pipeline** combined with redirection (e.g., `cat input.txt | grep error | sort > out.txt`).
  - Support `<` (input), `>` (output overwrite), and `>>` (output append).
- **Background Jobs (`&`):**
  - Run commands in the background when ending with `&` (e.g., `sleep 3 &`).
  - A dedicated **job-monitor thread** tracks background jobs and reports when they finish, using a **mutex-protected job table** and a **POSIX semaphore** to signal job events/completion.
- **Input Validation:**
  - Reject invalid CPU numbers (`N < 0` or `N >= get_nprocs()`).
  - Print clear errors for unknown commands, missing redirection files, or syntax errors (e.g., trailing `|`).

---

## 4. Repository Structure

```text
mini-shell/
├── Makefile                  # Builds bin/minishell with: gcc -Wall -Wextra -pthread
├── README.md                 # Overview, build/run steps, examples, module ownership
├── PROJECT_DOCUMENTATION.md  # This team specification
├── src/
│   ├── main.c                # Shell REPL loop, signal/cleanup setup, built-in dispatch
│   ├── shell.h               # Shared structs and function prototypes (agreed on Day 1)
│   ├── parser.c              # Module A: Tokenizer & Pipeline/Command parser
│   ├── executor.c            # Module A: fork(), pipe(), dup2(), execvp(), waitpid()
│   ├── redirection.c         # Module B: <, >, >> file descriptor redirection
│   ├── jobs.c                # Module B: Job table, mutex, semaphore, job-monitor thread
│   ├── affinity.c            # Module C: cpu, cpus built-ins, sched_setaffinity/getcpu
│   └── history.c             # Module C: Command history storage & display
└── tests/
    ├── test_plan.md          # 5+ documented test cases & expected outputs
    ├── test_redirection.c    # Unit test for Module B redirection
    ├── test_jobs.c           # Unit test for job-monitor thread + no-sync race demo
    ├── test_affinity.c       # Unit test for CPU pinning & validation
    └── stress_test.sh        # Automated stress test (pipelines + background jobs)
```

---

## 5. High-Level Architecture

```text
+-------------------------------------------------------------------+
|                     Mini Shell Process (main.c)                   |
|                                                                   |
|  [REPL Loop] ---> [Module A: Parser] ---> [Built-in Dispatcher]   |
|                         |                    (cd, exit, history,  |
|                         v                     cpu, cpus)          |
|                 [Module A: Executor]                              |
|                /        |           \                             |
|       (pipe 1)       (pipe 2)     (if '&' background)             |
|          v              v              v                          |
|     [Child 1] ---> [Child 2] ---> [Module B: Job Table]           |
|     - Module C:    - Module C:     (protected by mutex)           |
|       pin_to_cpu     pin_to_cpu          ^        |               |
|     - Module B:    - Module B:           |        | sem_post()    |
|       redirect(<)    redirect(>)   [Module B: Job-Monitor Thread] |
|     - execvp()     - execvp()       (waits on semaphore / reaps   |
|                                      finished children, prints    |
|                                      PID, TID, CPU#, status)      |
+-------------------------------------------------------------------+
```

---

## 6. Shared Interface Contract (`src/shell.h`)

All three members build against this shared header so everyone can work **in parallel** without blocking each other:

```c
#ifndef SHELL_H
#define SHELL_H

#include <sys/types.h>
#include <pthread.h>
#include <semaphore.h>

#define MAX_CMD_LEN   1024
#define MAX_ARGS      64
#define MAX_PIPELINE  16
#define MAX_JOBS      64
#define MAX_HISTORY   100

/* A single command in a pipeline */
typedef struct {
    char *argv[MAX_ARGS];   /* NULL-terminated argument array */
    char *input_file;       /* Path for '<', or NULL */
    char *output_file;      /* Path for '>' or '>>', or NULL */
    int append;             /* 1 for '>>', 0 for '>' */
} Command;

/* A full parsed line (1 or more piped commands) */
typedef struct {
    Command cmds[MAX_PIPELINE];
    int num_cmds;           /* Number of commands separated by '|' */
    int background;         /* 1 if trailing '&', else 0 */
    int target_cpu;         /* >= 0 if 'cpu N ...', -1 if using shell default */
} Pipeline;

/* Background job entry */
typedef struct {
    int job_id;
    pid_t pid;
    char cmd_str[MAX_CMD_LEN];
    int active;             /* 1 = running, 0 = finished/empty */
} Job;

/* --- Module A (Processes, Parser & Pipes) --- */
int parse_line(char *line, Pipeline *pl);
void free_pipeline(Pipeline *pl);
int execute_pipeline(const Pipeline *pl, const char *raw_cmd);

/* --- Module B (Redirection, Jobs & Synchronization) --- */
int apply_redirection(const Command *cmd);
int jobs_init(void);
void jobs_cleanup(void);
int jobs_add(pid_t pid, const char *cmd_str);
void jobs_notify_done(void); /* Signals semaphore */

/* --- Module C (Affinity, History & Validation) --- */
int get_active_cpu(void);
void set_active_cpu(int cpu);
int validate_cpu(int cpu);
int pin_process_to_cpu(pid_t pid, int cpu);
void cmd_cpu_info(pid_t pid); /* Implements 'cpus' built-in */
void history_add(const char *line);
void history_print(void);

#endif
```

---

## 7. Team Module Split (Parallel Development Plan)

Every member owns **one module** and must be able to explain every line of it in the individual viva.

### Member 1 — Module A: Processes, Parser & IPC
* **Files:** `src/main.c`, `src/parser.c`, `src/executor.c`
* **Responsibilities:**
  1. Read user input in a clean REPL loop (`minishell> `).
  2. Parse input into `Pipeline` and `Command` structs (`|`, `<`, `>`, `>>`, `&`).
  3. Implement built-ins `cd` and `exit`.
  4. Implement `execute_pipeline()`:
     - Create `N - 1` pipes for `N` commands.
     - `fork()` each child, wire `dup2()` for stdin/stdout pipes, close unused pipe file descriptors in both parent and children.
     - Call `pin_process_to_cpu()` (Module C) and `apply_redirection()` (Module B) before `execvp()`.
     - If foreground (`background == 0`), `waitpid()` for all children so **zero zombies** remain.
     - If background (`background == 1`), call `jobs_add()` (Module B).
* **How to test independently:** Test `parse_line()` and `execute_pipeline()` with 1, 2, and 3-stage pipelines (`ls -la | grep src | wc -l`) using stubbed `apply_redirection()` and `pin_process_to_cpu()` returning `0`.

### Member 2 — Module B: Redirection, Threads & Synchronization
* **Files:** `src/redirection.c`, `src/jobs.c`, `tests/test_redirection.c`, `tests/test_jobs.c`
* **Responsibilities:**
  1. Implement `apply_redirection()`:
     - `<`: `open(cmd->input_file, O_RDONLY)` -> `dup2(fd, STDIN_FILENO)` -> `close(fd)`
     - `>`: `open(cmd->output_file, O_WRONLY | O_CREAT | O_TRUNC, 0644)` -> `dup2(fd, STDOUT_FILENO)` -> `close(fd)`
     - `>>`: `open(cmd->output_file, O_WRONLY | O_CREAT | O_APPEND, 0644)` -> `dup2(fd, STDOUT_FILENO)` -> `close(fd)`
     - Check every return value and print clear errors (e.g., `perror`).
  2. Implement the **Job Table & Monitor Thread** (`jobs.c`):
     - Protect the `Job jobs[MAX_JOBS]` array with `pthread_mutex_t job_mutex`.
     - Use a POSIX semaphore (`sem_t job_sem`) to signal the monitor thread when jobs are active/completed (avoiding busy waiting).
     - The monitor thread reaps finished background children using `waitpid(..., WNOHANG)` under the mutex and prints completion info (Job ID, PID, monitor thread ID, CPU number via `sched_getcpu()`, exit status).
     - Support a compile-time or CLI flag (`--no-sync` or `-DNO_SYNC`) to demonstrate race conditions on the job table when mutex/semaphore are disabled.
* **How to test independently:** Write `tests/test_redirection.c` (forking `cat` with `<` and `>`) and `tests/test_jobs.c` (forking `sleep` jobs and verifying the monitor thread reaps them cleanly).

### Member 3 — Module C: CPU Affinity, Built-ins, Testing & Analysis
* **Files:** `src/affinity.c`, `src/history.c`, `tests/test_affinity.c`, `tests/stress_test.sh`, `tests/test_plan.md`
* **Responsibilities:**
  1. Implement `validate_cpu(int cpu)` using `get_nprocs()`.
  2. Implement `pin_process_to_cpu(pid_t pid, int cpu)` using `CPU_ZERO`, `CPU_SET`, and `sched_setaffinity()`.
  3. Implement Task 1 lab behavior:
     - `cpu N` sets the shell's active CPU (and pins the shell/future commands to CPU `N`).
     - `cpu N <command>` runs only that command on CPU `N`.
     - `cpus` prints total CPUs (`get_nprocs()`), current CPU (`sched_getcpu()`), and affinity mask (`sched_getaffinity()`) for the shell or a given PID.
  4. Implement `history_add()` and `history_print()` for the `history` built-in.
  5. Author `tests/test_plan.md` with **5+ documented test cases**, `tests/stress_test.sh` (many pipelines + background jobs), and collect output/screenshots for the final report.
* **How to test independently:** Build `tests/test_affinity.c` to fork child processes, pin them to different cores, and verify `sched_getcpu()` matches the requested core.

---

## 8. Integration Plan (Days 11–14)

1. **Merge Branches:** Merge `module-a`, `module-b`, and `module-c` into `main` via Pull Requests.
2. **Wire Hooks in `main.c` & `executor.c`:**
   - Ensure `jobs_init()` runs at shell startup and `jobs_cleanup()` runs on `exit`.
   - Ensure `history_add()` records every non-empty command.
   - Ensure `execute_pipeline()` calls `pin_process_to_cpu()` and `apply_redirection()` inside each forked child.
3. **Verify Zero Warnings:** Run `make clean && make` and confirm `gcc -Wall -Wextra` produces 0 warnings.
4. **Run Full Test Suite:** Execute all 5+ test cases, the stress test, and the `--no-sync` failure test. Check `ps aux` / `top` during and after runs to confirm **0 zombie processes**.

---

## 9. Deliverables & Grading Checklist

### Marking Scheme (20 Marks)
| Criterion | Marks | What Is Evaluated |
| :--- | :---: | :--- |
| Functionality | 6.0 | All required features (`cd`, `exit`, `history`, `cpu`, `cpus`, 3-cmd pipe + redirection, `&`) work |
| Use of OS Concepts | 5.0 | `fork`, `wait`, `pipe`, `dup2`, `pthread`, mutex, semaphore, `sched_setaffinity`, no zombies/races |
| Testing & Robustness | 1.5 | 5+ documented tests, stress test, no-sync test, syscall error checking, input validation |
| Code Quality & Docs | 1.5 | Clean modular structure, comments, warning-free `Makefile`, complete `README.md` |
| Report (PDF, 6–10 pages) | 2.0 | Architecture diagram, OS concept code snippets, test results, challenges, contribution table |
| Live Demo & Viva | 4.0 | ~10 min group demo + **individual** viva on your module and the whole project |

### GitHub & Submission Rules
- **Private GitHub Repository** shared with the instructor containing `src/`, `Makefile`, `README.md`, and `tests/`.
- **Minimum 5 commits per member** from their own GitHub account.
- **No unexplainable code:** Every member must be able to explain their module line-by-line during the viva.

