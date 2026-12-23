# Part 2 — Security Design Principles
*Slide 13*

There are **8 classic security principles** proposed by Saltzer and Schroeder in 1975.

Understand them through examples instead of memorizing complicated definitions.

## 1. Economy of Mechanism

Keep the design simple.

The more complicated your code is, the harder it becomes to identify security bugs.

**Remember:** Keep it simple.

## 2. Fail-Safe Defaults

Access should be denied by default and granted only when explicitly authorized.

**Example:** If the university portal's permission verification system fails, it should deny access.

**Remember:** Default = Deny.

## 3. Complete Mediation

Check permissions every time a protected resource is accessed.

**Example:** A teacher logs in, but their teaching privileges are later revoked. The system should check their current permissions whenever they try to modify marks.

**Remember:** Check every access, every time.

## 4. Open Design

Security should remain effective even if attackers know how the system is designed.

**Example:** An encryption algorithm can be publicly known while its secret key remains protected.

**Remember:** Security shouldn't depend on hiding the design.

## 5. Separation of Privilege

Require multiple independent conditions to perform sensitive operations.

**Example:** A bank transaction requires both a password and an OTP.

**Remember:** Multiple conditions.

## 6. Least Privilege ⭐

Give users and programs only the permissions required to perform their tasks.

**Example:** A student can view their marks but cannot modify them.

**Remember:** Minimum necessary permissions.

## 7. Least Common Mechanism

Minimize resources shared between different users or programs.

**Example:** Give each user a separate private temporary directory instead of sharing one unrestricted directory.

**Remember:** Minimize sharing.

## 8. Psychological Acceptability

Security mechanisms should be easy for users to understand and use.

**Example:** If a security procedure is extremely complicated, users might try to bypass it.

**Remember:** Make security user-friendly.

### Quick revision table

| Principle | Keyword |
|---|---|
| Economy of Mechanism | Simplicity |
| Fail-Safe Defaults | Default deny |
| Complete Mediation | Always check |
| Open Design | Public design |
| Separation of Privilege | Multiple conditions |
| Least Privilege | Minimum permissions |
| Least Common Mechanism | Minimum sharing |
| Psychological Acceptability | User-friendly |

**MCQ trap:** Don't confuse separation of privilege, least privilege and least common mechanism.

---

# Part 3 — Handling Program Input
*Slides 16–27*

This is one of the most important sections of your lecture.

## 1. What is Program Input?

Anything a program receives from outside.

- Keyboard
- Files
- Network
- Configuration files
- Environment variables
- Command-line arguments

**Golden rule:** Treat all external input as potentially dangerous.

Always check its size, type, format and range before using it.

---

## 2. Buffer Overflow ⭐⭐⭐

First, what is a buffer?

A buffer is a temporary area in memory used to store data.

Suppose we declare a character array in C.

```c
char name[5];
```

It has space for five bytes.

### Normal input

We enter `ABCD`.

| Memory 1 | Memory 2 | Memory 3 | Memory 4 | Memory 5 |
|---|---|---|---|---|
| A | B | C | D | \0 |

Everything fits perfectly.

### Excessive input

Suppose the program copies `ABCDEFG` without checking its length.

| 1 | 2 | 3 | 4 | 5 | 6 🚨 | 7 🚨 | 8 🚨 |
|---|---|---|---|---|---|---|---|
| A | B | C | D | E | F | G | \0 |

The extra data goes beyond the allocated memory.

This is called a **buffer overflow**.

### Consequences

- Memory corruption
- Program crashes
- Unexpected behavior
- Possible unauthorized code execution

### Prevention

- Validate input length.
- Check buffer boundaries.
- Use memory-safe operations.

**Exam definition:** A buffer overflow occurs when a program writes more data into a buffer than its allocated capacity.

**MCQ trap:** A `char name[5]` array can store a conventional C string containing at most **4 single-byte characters**, because one byte is required for `\0`.

---

## 3. Interpretation of Input

Computers store everything as bits.

However, the same bits can represent different things depending on how they are interpreted.

For example, consider these eight bits.

`01000001`

| Interpretation | Meaning |
|---|---|
| Unsigned integer | 65 |
| ASCII character | A |

Programs must correctly understand the type and encoding of incoming data.

Incorrect interpretation can introduce vulnerabilities.

---

## 4. Injection Attacks ⭐⭐⭐

Normally, a program expects users to provide **data**.

An injection attack occurs when untrusted input is interpreted as instructions and influences program execution.

Imagine ordering food at a restaurant. Instead of simply ordering food, someone includes unauthorized instructions for the restaurant's employees, and the employees follow them.

That's the basic idea.

### Types of injection attacks

| Attack | What gets manipulated? |
|---|---|
| SQL Injection | Database queries |
| Command Injection | Operating system commands |
| Code Injection | Application code execution |
| XSS | Scripts executed in a user's browser |

Let's understand them individually.

### A. SQL Injection

An attacker supplies input that changes the intended meaning of an SQL query.

**Example:** A login system incorrectly combines user input directly with its database query, allowing the query's intended logic to change.

Possible consequences include unauthorized database access, modification or deletion.

**Prevention:** Parameterized queries and input validation.

**Keyword:** Database.

### B. Command Injection

An application passes untrusted input to an operating system command in an unsafe way.

This may cause unintended operating system commands to execute.

**Keyword:** Operating system.

### C. Code Injection

A program receives untrusted input and executes it as programming code.

**Keyword:** Executable code.

---

## 5. Cross-Site Scripting (XSS) ⭐⭐⭐

Imagine you've developed a website where students can post comments.

A malicious user submits a comment containing harmful JavaScript.

The website displays it without safely encoding it.

When another student opens the page, their browser executes that script.

```mermaid
flowchart TD
    A["Attacker submits malicious comment"] --> B["Website accepts the comment"]
    B --> C["Website displays unsafe content"]
    C --> D["Another student opens the page"]
    D --> E["Student's browser executes the script"]
    E --> F["Student's information or session may be compromised"]
```

### Why does this happen?

The browser treats the script as part of the trusted website.

### Two XSS types relevant to your slides

| Stored XSS | Reflected XSS |
|---|---|
| Malicious input is saved on the website | Malicious input is immediately returned in a response |
| Persistent | Usually non-persistent |
| Example — saved blog comment | Example — unsafe search results page |

### Prevention

- Use context-appropriate output encoding.
- Validate incoming data.
- Safely sanitize HTML when allowing formatted content.

### SQL Injection vs XSS

| Feature | SQL Injection | XSS |
|---|---|---|
| Target | Database | User's browser |
| Language commonly involved | SQL | JavaScript |
| Execution location | Database system | Client browser |
| Primary prevention | Parameterized queries | Output encoding |

**Important:** XSS involves both input and output handling.

---

## 6. Validating Input Syntax ⭐

There are two approaches.

### Allowlisting (Whitelisting)

Specify what is allowed. Reject everything else.

For example, a university registration field accepts only digits.

### Denylisting (Blacklisting)

Specify what is dangerous. Allow everything else.

| Allowlisting | Denylisting |
|---|---|
| Known acceptable input | Known dangerous input |
| Generally preferred for validation | Can miss unknown dangerous patterns |
| Defines what is allowed | Defines what is blocked |

**According to your slides, compare input against what is known to be acceptable.**

### Regular Expressions (Regex)

A regex describes a pattern of acceptable characters.

For example,

```regex
^[0-9]{5}$
```

This accepts exactly five digits.

| Input | Result |
|---|---|
| 12345 | ✅ Accepted |
| 1234 | ❌ Rejected |
| 12ABC | ❌ Rejected |
| 123456 | ❌ Rejected |

---

## 7. Validating Numeric Input ⭐

Remember signed and unsigned integers from programming?

| Type | 8-bit range |
|---|---|
| Signed | -128 to 127 |
| Unsigned | 0 to 255 |

Consider the same binary value.

`11111111`

- Signed interpretation (two's complement) = **-1**
- Unsigned interpretation = **255**

Incorrectly mixing signed and unsigned numbers can cause incorrect comparisons and size checks.

This can contribute to buffer overflow vulnerabilities.

**Remember:** Same bits, different interpretation.

---

## 8. Input Fuzzing ⭐⭐⭐

Imagine you have developed a calculator and want to find hidden bugs.

Instead of testing only normal inputs, you automatically generate thousands of unusual inputs.

| Input | Purpose |
|---|---|
| `10` | Normal input |
| `-999999` | Negative value |
| `ABC` | Invalid type |
| Empty input | Missing value |
| Extremely long input | Size handling |
| Random characters | Unexpected behavior |

This testing technique is called **fuzzing**.

**Exam definition:** Fuzzing is an automated software testing technique that supplies random, malformed or unexpected inputs to identify bugs and vulnerabilities.

### Advantages

- Relatively inexpensive.
- Can discover unexpected bugs.
- Improves reliability and security.
- Can operate with few assumptions about expected input.

### Types mentioned in your slides

- **Random fuzzing:** Generates random inputs.
- **Template-based fuzzing:** Generates inputs based on predefined patterns.

Template-based fuzzing may miss unexpected bugs, so random testing is also useful.

---

# ⚡ 30-second revision

| If the question mentions... | Think of... |
|---|---|
| Minimum permissions | Least privilege |
| Multiple independent conditions | Separation of privilege |
| Check every access | Complete mediation |
| Default deny | Fail-safe defaults |
| Excess data written beyond memory | Buffer overflow |
| Manipulating database queries | SQL injection |
| Manipulating OS commands | Command injection |
| Executing untrusted application code | Code injection |
| Malicious script in browser | XSS |
| Known acceptable input | Allowlisting |
| Random abnormal test inputs | Fuzzing |
| Same bits with different meanings | Data interpretation |

# 🧠 Quick Test 2

Try answering these mentally.

1. A program requires both a password and an OTP. Which security principle?
2. A program generates 100,000 random inputs to discover crashes. Which technique?
3. A malicious script is permanently saved in a website's comment section. Which attack?
4. Why is allowlisting generally preferred over denylisting?
5. What is the maximum C string length in `char data[10]`, assuming single-byte characters?
6. What is `11111111` as an unsigned 8-bit integer?
7. Which attack targets the victim's browser?
8. What is the difference between complete mediation and least privilege?

