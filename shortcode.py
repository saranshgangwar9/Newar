# try/shortcode.py

# 1. Hello message
def hello(name):
    print(f"Hello {name}!")

# 2. Add multiple numbers
def add(*args):
    return sum(args)

# 3. Multiply multiple numbers
def multiply(*args):
    result = 1
    for num in args:
        result *= num
    return result

# 4. Reverse a string
def reverse_string(s):
    return s[::-1]

# 5. Count words in string
def word_count(s):
    return len(s.split())

# 6. Check if number is even
def is_even(n):
    return n % 2 == 0

# 7. Check if number is odd
def is_odd(n):
    return n % 2 != 0

# 8. Find max in a list
def max_in_list(lst):
    return max(lst)

# 9. Find min in a list
def min_in_list(lst):
    return min(lst)

# 10. Sum of list
def sum_list(lst):
    return sum(lst)

# 11. Flatten a list of lists
def flatten(lst):
    return [item for sublist in lst for item in sublist]

# 12. Swap two values
def swap(a, b):
    return b, a

# 13. Repeat a string n times
def repeat(s, n):
    return s * n

# 14. Square of a number
def square(n):
    return n ** 2

# 15. Cube of a number
def cube(n):
    return n ** 3

# 16. Factorial of a number
def factorial(n):
    if n <= 1:
        return 1
    else:
        return n * factorial(n-1)

# 17. Check if palindrome
def is_palindrome(s):
    s = s.replace(" ", "").lower()
    return s == s[::-1]

# 18. Merge two lists
def merge_lists(a, b):
    return a + b