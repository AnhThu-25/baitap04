# 1.Write a Python function to find the maximum of three numbers.
def max_of_numbers(*args):
    m = args[0]
    for x in args:
        if x > m:
            m = x
    return m
# 2.Write a Python function to sum all the numbers in a list.
def sum_list(numbers):
    s = 0
    for n in numbers:
        s += n
    return s
# 3.Write a Python program to reverse a string.
def reverse_string(s):
    result = ""
    for ch in s:
        result = ch + result
    return result
# 4.Write a Python function to calculate the factorial of a number (a non-negative integer). The function accepts the number as an argument.
def factorial(n):
    if n == 0 or n == 1:
        return 1
    f = 1
    for i in range(2, n+1):
        f *= i
    return f
# 5.Write a Python function that takes a number as a parameter and checks whether the number is prime or not.
def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0:
            return False
        return True
# 6.Write a Python function to print
    # 1.all prime numbers that less than a number (enter prompt keyboard).
def primes_less_than(n):
    primes = []
    for x in range(2, n):
        is_p = True
        for i in range(2, int(x ** 0.5) + 1):
            if x % i == 0:
                is_p = False
                break
        if is_p:
            primes.append(x)
    return primes
    # 2.the first N prime numbers
def first_n_primes(N):
    primes = []
    x = 2
    while len(primes) < N:
        is_p = True
        for i in range(2, int(x ** 0.5) + 1):
            if x % i == 0:
                is_p = False
                break
        if is_p:
            primes.append(x)
        x += 1
    return primes
# 7.Write a Python function to check whether a number is "Perfect" or not. Then print all perfect number that less than 1000.
def is_perfect(n):
    divisors = [i for i in range(1, n) if n % i == 0]
    return sum(divisors) == n
def perfect_numbers_under_1000():
    return [n for n in range(2, 1000) if is_perfect(n)]
# 8.Write a Python function to check whether a string is a pangram or not.
# (Note : Pangrams are words or sentences containing every letter of the alphabet at least once. For example : "The quick brown fox jumps over the lazy dog"
import string

def is_pangram(s):
    alphabet = set(string.ascii_lowercase)
    return alphabet <= set(s.lower())

if __name__ == '__main__':
    print("Max:", max_of_numbers(12, 4, 20))
    print("Sum:", sum_list([1, 2, 3, 4, 5]))
    print("Reverse:", reverse_string("hello"))
    print("Factorial:", factorial(4))
    print("is_prime:", is_prime(7))
    print("Primes less than 30:", primes_less_than(30))
    print("First 20 primes:", first_n_primes(20))
    print("Perfect numbers under 1000: ", perfect_numbers_under_1000())
    print("Pangram:", is_pangram("The quick brown fox jumps over the lazy dog"))

