# Add two numbers and return the result
def add_numbers(a, b):
    """Returns the sum of two numbers."""
    return a + b

# Check whether a number is even or odd
def check_even_odd(num):
    """Checks if a number is even or odd."""
    if num % 2 == 0:
        return "Even"
    else:
        return "Odd"

# Factorial of a number (using a function)
def factorial(n):
    """Calculates the factorial of a number."""
    result = 1
    for i in range(1, n + 1):
        result *= i
    return result

# Return maximum value from a list
def find_max(lst):
    """Finds the maximum value in a list."""
    if not lst:
        return None
    max_value = lst[0]
    for num in lst:
        if num > max_value:
            max_value = num
    return max_value

#  Check if a number is prime
def is_prime(num):
    """Checks if a number is prime."""
    if num < 2:
        return False
    for i in range(2, int(num ** 0.5) + 1):
        if num % i == 0:
            return False
    return True

 # Reverse a string (without built-in reverse)
def reverse_string(string):
    """Reverses a string."""
    reversed_string = ""
    for i in range(len(string) - 1, -1, -1):
        reversed_string += string[i]
    return reversed_string

# Simple calculator function
def calculator(a, b, operator):
    """Performs basic arithmetic operations."""
    if operator == "+":
        return a + b
    elif operator == "-":
        return a - b
    elif operator == "*":
        return a * b
    elif operator == "/":
        if b != 0:
            return a / b
        else:
            return "Error: Division by zero"
    else:
        return "Invalid operator"

# Remove duplicates from a list
def remove_duplicates(lst):
    """Removes duplicate items from a list."""
    unique_list = []
    for item in lst:
        if item not in unique_list:
            unique_list.append(item)
    return unique_list

# Recursive function — sum of digits
def sum_of_digits(n):
    """Recursively calculates the sum of digits."""
    n = abs(n)
    if n == 0:
        return 0
    return (n % 10) + sum_of_digits(n // 10)

# Count vowels in a string
def count_vowels(text):
    """Counts the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    count = 0
    for char in text:
        if char in vowels:
            count += 1
    return count

if __name__ == "__main__":
    print(f"add_numbers(10, 5): {add_numbers(10, 5)}")
    print(f"check_even_odd(7): {check_even_odd(7)}")
    print(f"factorial(5): {factorial(5)}")
    print(f"find_max([3, 1, 4, 1, 5, 9]): {find_max([3, 1, 4, 1, 5, 9])}")
    print(f"is_prime(29): {is_prime(29)}")
    print(f"reverse_string('Python'): {reverse_string('Python')}")
    print(f"calculator(10, 2, '*'): {calculator(10, 2, '*')}")
    print(f"remove_duplicates([1, 2, 2, 3, 3, 3]): {remove_duplicates([1, 2, 2, 3, 3, 3])}")
    print(f"sum_of_digits(12345): {sum_of_digits(12345)}")
    print(f"count_vowels('Artificial Intelligence'): {count_vowels('Artificial Intelligence')}")
