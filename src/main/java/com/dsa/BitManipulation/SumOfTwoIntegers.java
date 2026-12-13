package com.dsa.BitManipulation;

// Adding two integers without using the '+' operator, we use XOR for addition
// And carry for whom we use the AND operator to identify the carry bits and LEFT SHIFT

public class SumOfTwoIntegers {
    public int getSum(int a, int b) {

        while (b != 0) {

            int carry = (a & b) << 1;

            a = a ^ b;

            b = carry;
        }

        return a;
    }
}