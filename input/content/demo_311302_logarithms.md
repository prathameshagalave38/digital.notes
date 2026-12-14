# Basic Mathematics — Laws of Logarithms

## Unit Overview
This demonstration unit introduces **Logarithms** as the inverse operation of exponentiation and presents the fundamental **Laws of Logarithms** used to simplify algebraic expressions, solve exponential equations, and analyze algorithmic complexity in Computer Engineering.

## Learning Outcomes
1. Convert equations between exponential form and logarithmic form accurately.
2. Apply the **Product**, **Quotient**, **Power**, and **Change of Base** laws to simplify logarithmic expressions.
3. Evaluate common logarithms (base 10) and natural logarithms (base e) in engineering problems.

## 1. Introduction & Definition

Logarithms were introduced to convert tedious multiplications and divisions into simple additions and subtractions. In computer science, logarithms appear in binary search (`O(log_2 n)`), tree heights, and information entropy.

Definition: If `a > 0`, `a != 1`, and `a^x = N` (where `N > 0`), then the exponent `x` is called the __logarithm of N to the base a__, written as `log_a(N) = x`.

```diagram
{"nodes": ["Exponential: a^x = N", "Logarithmic: log_a(N) = x", "Inverse Relationship"], "direction": "horizontal", "caption": "Figure 1: Relationship between exponential and logarithmic forms."}
```

Warning: The argument `N` of a real logarithm must always be strictly positive (`N > 0`), and the base `a` must satisfy `a > 0` and `a != 1`. !!log_a(0) and log_a(-5) are undefined in real numbers.!!

## 2. Types of Logarithms

| Type | Base | Standard Notation | Primary Engineering Use |
| :--- | :---: | :---: | :--- |
| **Common Logarithm** | 10 | `log_10(x)` or `log(x)` | Decibel scales, pH, scientific notation |
| **Natural Logarithm** | `e` (~2.71828) | `log_e(x)` or `ln(x)` | Calculus, continuous growth, physics |
| **Binary Logarithm** | 2 | `log_2(x)` | Algorithm complexity, bits & data size |

## 3. Fundamental Laws of Logarithms

```formula
log_a(m * n) = log_a(m) + log_a(n)
```

```formula
log_a(m / n) = log_a(m) - log_a(n)
```

```formula
log_a(m^k) = k * log_a(m)
```

```formula
log_b(m) = log_a(m) / log_a(b)   [Change of Base Rule]
```

Remember: ==log_a(1) = 0== for any valid base `a`, and ==log_a(a) = 1== because `a^0 = 1` and `a^1 = a`.

## 4. Worked Examples

Example 1: Convert `2^5 = 32` into logarithmic form and `log_10(1000) = 3` into exponential form. Solution: Since `a^x = N` corresponds to `log_a(N) = x`, `2^5 = 32` becomes `log_2(32) = 5`. Similarly, `log_10(1000) = 3` becomes `10^3 = 1000`.

Example 2: Simplify `log_10(25) + log_10(4)` using the Product Law. Solution: Applying `log_a(m) + log_a(n) = log_a(m * n)`, we get `log_10(25 * 4) = log_10(100) = log_10(10^2) = 2 * log_10(10) = 2`.

Example 3: Evaluate `log_2(64) - log_2(8)`. Solution: Using the Quotient Law, `log_2(64 / 8) = log_2(8) = log_2(2^3) = 3`.

## Quick Revision
- **Inverse Rule**: `a^x = N` if and only if `log_a(N) = x` (`a > 0, a != 1, N > 0`).
- **Product Law**: `log_a(m * n) = log_a(m) + log_a(n)`.
- **Quotient Law**: `log_a(m / n) = log_a(m) - log_a(n)`.
- **Power Law**: `log_a(m^k) = k * log_a(m)`.
- **Change of Base**: `log_b(m) = log_a(m) / log_a(b)`.

## Chapter Summary
Logarithms provide the inverse mapping to exponentiation and obey four core algebraic laws—Product, Quotient, Power, and Change of Base—that simplify complex multiplicative expressions into linear arithmetic.
