# Upgraded Academic Notes Demonstration

## Unit Overview
This demonstration unit integrates **vector-typeset mathematics**, **complete verified Python programming**, **MSBTE mark-wise questions and answers** (2, 4, and 6 marks), and **intelligent SVG academic diagrams** in a single A4 print-ready document.

## Learning Outcomes
1. Apply properly typeset mathematical formulas including quadratic equations, summations, integrals, and matrices.
2. Implement and trace a complete Python program with verified execution output and memory visualization.
3. Structure MSBTE examination answers accurately for 2-mark, 4-mark, and 6-mark questions.

## Part 1: Mathematical Formula Typesetting

Definition: A **quadratic equation** in one variable $x$ is a second-degree polynomial equation of the standard form $ax^2 + bx + c = 0$, where __a, b, and c are real coefficients and a != 0__.

```formula
name: Quadratic Formula (Roots of Quadratic Equation)
expr: x = \frac{-b \pm \sqrt{b^2 - 4ac}}{2a}
variables: a = quadratic coefficient; b = linear coefficient; c = constant term
units: Dimensionless (or same units as x)
conditions: a != 0; real roots exist when b^2 - 4ac >= 0
example: For x^2 - 5x + 6 = 0, x = (5 ± sqrt(25 - 24))/2 => x = 3 or x = 2
```

Important mathematical operators such as summations, definite integrals, limits, and matrices are also rendered as crisp textbook notation:

```formula
name: Mean, Definite Integral, and 2x2 Matrix
expr: \bar{x} = \frac{1}{n} \sum_{i=1}^{n} x_i \\ \int_{0}^{1} x^2 \, dx = \frac{1}{3}
variables: n = number of observations; x_i = i-th data value
```

```formula
name: 2x2 Coefficient Matrix
expr: A = \begin{bmatrix} a_{11} & a_{12} \\ a_{21} & a_{22} \end{bmatrix}
variables: a_ij = element in row i and column j
```

```diagram
{
  "type": "math_graph",
  "title": "Graph of Quadratic Function y = x^2 - 5x + 6",
  "function": "x**2 - 5*x + 6",
  "xmin": 0,
  "xmax": 5,
  "xlabel": "x",
  "ylabel": "y",
  "caption": "Figure 1: Roots at x = 2 and x = 3 where the curve crosses y = 0.",
  "explanation": "The parabola opens upward (a = 1 > 0) and intersects the x-axis at x = 2 and x = 3, matching the roots obtained from the quadratic formula."
}
```

## Part 2: Complete Programming Topic — Factorial of a Number (Python)

Definition: The **factorial** of a non-negative integer $n$ (denoted $n!$) is the __product of all positive integers less than or equal to n__, with $0! = 1$.

```diagram
{
  "type": "flowchart",
  "title": "Flowchart: Iterative Factorial Calculation",
  "direction": "horizontal",
  "nodes": [
    {"label": "Start", "kind": "start"},
    {"label": "Read num = 5", "kind": "process"},
    {"label": "Loop i: 1 to num", "kind": "decision"},
    {"label": "fact = fact * i", "kind": "process"},
    {"label": "Print fact", "kind": "end"}
  ],
  "caption": "Figure 2: Control flow for computing factorial iteratively.",
  "explanation": "The accumulator variable fact is initialized to 1 and multiplied sequentially by i from 1 to num before printing the final result."
}
```

```python
def compute_factorial(num: int) -> int:
    """Compute factorial of a non-negative integer iteratively."""
    if num < 0:
        raise ValueError("Factorial is not defined for negative numbers.")
    factorial = 1
    for i in range(1, num + 1):
        factorial *= i
    return factorial


if __name__ == "__main__":
    n = 5
    result = compute_factorial(n)
    print(f"Input Number: {n}")
    print(f"Factorial: {result}")
```

```verified-output
Input Number: 5
Factorial: 120
```

```diagram
{
  "type": "memory_layout",
  "title": "Iteration Trace of Variable 'factorial' for n = 5",
  "cells": [
    {"address": "init", "value": "1"},
    {"address": "i=1", "value": "1"},
    {"address": "i=2", "value": "2"},
    {"address": "i=3", "value": "6"},
    {"address": "i=4", "value": "24"},
    {"address": "i=5", "value": "120"}
  ],
  "caption": "Figure 3: Step-by-step memory state of factorial across loop iterations.",
  "explanation": "Each iteration updates the accumulator in-place using O(1) auxiliary memory and O(n) time complexity."
}
```

Warning: Never initialize `factorial = 0`, because multiplying by zero in every iteration will always produce `0` instead of $n!$.

## Part 3: MSBTE Mark-Wise Questions & Answers

### Q1. [2 Marks] [Practice Question] Define an algorithm and state two characteristics.

An **algorithm** is a __finite, step-by-step, unambiguous procedure__ designed to solve a specific computational problem and produce a valid output.

- **Finiteness:** An algorithm must always terminate after a finite number of steps.
- **Definiteness:** Every instruction must be clear, precise, and free from ambiguity.

### Q2. [4 Marks] [Practice Question] Differentiate between Compiler and Interpreter.

A language translator converts high-level source code into machine-executable instructions. Both **Compiler** and **Interpreter** perform translation, but they differ in execution strategy and error reporting:

| Parameter | Compiler | Interpreter |
| :--- | :--- | :--- |
| Translation Unit | Translates the entire program at once | Translates and executes line by line |
| Execution Speed | Faster after compilation | Slower during execution |
| Object Code | Generates standalone machine/object code | Does not generate standalone object code |
| Error Detection | Displays all syntax errors together | Stops at the first syntax error encountered |
| Examples | C, C++ (GCC) | Python (CPython), JavaScript |

### Q3. [6 Marks] [PYQ Summer 2024] Draw and explain the layered architecture of an Operating System.

An **Operating System (OS)** is system software that acts as an intermediary between computer hardware and user applications, managing CPU, memory, I/O devices, and files efficiently.

```diagram
{
  "type": "architecture",
  "title": "Layered Operating System Architecture",
  "layers": [
    {"name": "User & Application Layer", "blocks": ["Shell / GUI", "Compilers", "User Programs"]},
    {"name": "System Call Interface", "blocks": ["POSIX / Win32 API", "Interrupt Traps"]},
    {"name": "OS Kernel Services", "blocks": ["Process Scheduler", "Memory Manager", "File System", "I/O Drivers"]},
    {"name": "Hardware Layer", "blocks": ["CPU", "RAM", "Disk & Network I/O"]}
  ],
  "caption": "Figure 4: Four-layer Operating System architecture separating user space from hardware.",
  "explanation": "User applications interact with hardware strictly through the System Call Interface and Kernel Services, ensuring protection and hardware abstraction."
}
```

1. **User and Application Layer:** Provides the graphical interface (GUI), command-line shell, and application programs where users perform tasks without direct hardware access.
2. **System Call Interface:** Acts as a controlled gateway that switches execution from user mode to kernel mode when an application requests OS services such as file I/O or process creation.
3. **Process Management:** Schedules CPU time among competing processes, handles context switching, and coordinates synchronization and inter-process communication.
4. **Memory Management:** Allocates and deallocates RAM to active processes, maintains page tables for virtual memory, and protects process address spaces.
5. **File System & I/O Management:** Organizes persistent data into directories and files on secondary storage while device drivers abstract hardware-specific controller details.
6. **Hardware Layer:** Consists of physical resources—CPU, main memory, storage drives, and network interfaces—controlled exclusively by kernel-mode drivers.

Remember: In an MSBTE 6-mark **Draw and Explain** question, always draw a clean, labeled layered block diagram first and then explain each layer's responsibility clearly.

## Quick Revision
- Use `$$...$$` or ```` ```formula ```` for vector-typeset equations with horizontal fraction bars, roots, integrals, and matrices.
- Pair every complete program with a verified or expected output block.
- Match MSBTE answer depth to 2, 4, or 6 marks and the question's command word.

## Chapter Summary
This upgraded digital notes engine combines STIX-based vector mathematics, Pygments syntax-highlighted code with verified execution, mark-calibrated MSBTE Q&A cards, and multi-type SVG academic diagrams into a unified A4 PDF pipeline.
