package com.example.math;

/**
 * Simple calculator for demonstration.
 * @since 1.0
 */
public class Calculator {
    /**
     * Add two integers.
     * @param a first
     * @param b second
     * @return sum
     */
    public int add(int a, int b) { return a + b; }

    /**
     * Divide two integers.
     * @param a numerator
     * @param b denominator
     * @return quotient
     * @throws IllegalArgumentException if b == 0
     */
    public double divide(int a, int b) {
        if (b == 0) throw new IllegalArgumentException("denominator must not be zero");
        return (double) a / b;
    }
}
