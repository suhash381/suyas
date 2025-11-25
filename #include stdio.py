#include <stdio.h>
#include <limits.h> // For LLONG_MAX and LLONG_MIN

// Function to calculate factorial of a long integer
long long calculateFactorial(int n) {
    long long result = 1;
    if (n < 0) {
        printf("Factorial of negative numbers is not defined.\n");
        return -1; // Indicate error
    }
    for (int i = 1; i <= n; i++) {
        if (result > LLONG_MAX / i) { // Check for overflow
            printf("Factorial overflow for n = %d\n", n);
            return -2; // Indicate overflow
        }
        result *= i;
    }
    return result;
}

// Functioinclude <stdio.h>
#include <limits.h> // For LLONG_MAX and LLONG_MIN

// Function to calculate factorial of a long integer
long long calculateFactorial(int n) {
    long long result = 1;
    if (n < 0) {
        printf("Factorial of negative numbers is not defined.\n");
        return -1; // Indicate error
    }
    for (int i = 1; i <= n; i++) {
        if (result > LLONG_MAX / i) { // Check for overflow
            printf("Factorial overflow for n = %d\n", n);
            return -2; // Indicate overflow
        }
        result *= i;
    }
    return result;
}

n to check if a number is prime
int isPrime(long long num) {
    if (num <= 1) return 0; // 0 and 1 are not prime
    for (long long i = 2; i * i <= num; i++) {
        if (num % i == 0) {
            return 0; // Not prime
        }
    }
    return 1; // Prime
}
#include <stdio.h>
#include <limits.h> // For LLONG_MAX and LLONG_MIN

// Function to calculate factorial of a long integer
long long calculateFactorial(int n) {
    long long result = 1;
    if (n < 0) {
        printf("Factorial of negative numbers is not defined.\n");
        return -1; // Indicate error
    }
    for (int i = 1; i <= n; i++) {
        if (result > LLONG_MAX / i) { // Check for overflow
            printf("Factorial overflow for n = %d\n", n);
            return -2; // Indicate overflow
        }
        result *= i;
    }
    return result;
}

// Function t(choice) {
        case 1: {
            long long fact = calculateFactorial((int)num1);
            if (fact != -1 && fact != -2) {
                printf("Factorial of %ld is %lld\n", num1, fact);
            }
            break;
        }
        case 2: {
            if (isPrime(num2)) {
                printf("%lld is a prime number.\n", num2);
            } else {
                printf("%lld is not a prime number.\n", num2);
            }
o check if a number is prime
int isPrime(long long num) {
    if (num <= 1) return 0; // 0 and 1 are not prime
    for (long long i = 2; i * i <= num; i++) {
        if (num % i == 0) {
            return 0; // Not prime
        }
    }
    return 1; // Prime
}

// Main function
int main() {
    long int num1;
    long long num2;
    int choice;

    printf("Enter a long integer (num1): ");
    scanf("%ld", &num1);

    printf("Enter a long long integer (num2): ");
    scanf("%lld", &num2);

    printf("\n--- Operations ---\n");
    printf("1. C(choice) {
        case 1: {
            long long fact = calculateFactorial((int)num1);
            if (fact != -1 && fact != -2) {
                printf("Factorial of %ld is %lld\n", num1, fact);
            }
            break;
        }
        case 2: {
            if (isPrime(num2)) {
                printf("%lld is a prime number.\n", num2);
            } else {
                printf("%lld is not a prime number.\n", num2);
            }
alculate factorial of num1\n");
    printf("2. Check if num2 is prime\n");
    printf("3. Display sizes of data types\n");
    printf("Enter your choice: ");
    scanf("%d", &choice);

    switch (choice) {
        case 1: {
            long long fact = calculateFactorial((int)num1);
            if (fact != -1 && fact != -2) {
                printf("Factorial of %ld is %lld\n", num1, fact);
            }
            break;
        }
        case 2: {
            if (isPrime(num2)) {
                printf("%lld is a prime number.\n", num2);
            } else {
                printf("%lld is not a prime number.\n", num2);
            }
            break;
        }
        case 3: {
            printf("Size of int = %zu bytes\n", sizeof(int));
            printf("Size of long int = %zu bytes\n", sizeof(long int));
            printf("Size of long long int = %zu bytes\n", sizeof(long long int));
            printf("Size of double = %zu bytes\n", sizeof(double));
            printf("Size of long double = %zu bytes\n", sizeof(long double));
            break;
        }
        default:
            printf("Invalid choice.\n");
            break;
    }

    return 0;
}    printf("Enter your choice: ");
    scanf("%d", &choice);

    switch (choice) {
        case 1: {
            long long fact = calculateFactorial((int)num1);
            if (fact != -1 && fact != -2) {
                printf("Factorial of %ld is %lld\n", num1, fact);
            }
            break;
        }
        case 2: {
            if (isPrime(num2)) {
                printf("%lld is a prime number.\n", num2);
            } else {
                printf("%lld is not a prime number.\n", num2);
            }
            break;
        }
        case 3: {
            printf("Size of int = %zu bytes\n", sizeof(int));
            printf("Size of long int = %zu bytes\n", sizeof(long int));
            printf("Size of long long int = %zu bytes\n", sizeof(long long int));
            printf("Size of double = %zu bytes\n", sizeof(double));
            printf("Size of long double = %zu bytes\n", sizeof(long double));
            break;
        }
        default:
            printf("Invalid choice.\n");
            break;
    }

    return 0;
}