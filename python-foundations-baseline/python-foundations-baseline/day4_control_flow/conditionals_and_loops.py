# Day 4: Five Conditional and Loop Exercises

# Exercise 1: Even or Odd Checker
def check_even_odd(n):
    return "Even" if n % 2 == 0 else "Odd"

# Exercise 2: Grade Classifier
def get_grade(score):
    if score >= 90:
        return "A"
    elif score >= 80:
        return "B"
    elif score >= 70:
        return "C"
    elif score >= 60:
        return "D"
    return "F"

# Exercise 3: Sum of First N Natural Numbers (Loop)
def sum_natural_numbers(n):
    total = 0
    for i in range(1, n + 1):
        total += i
    return total

# Exercise 4: Countdown Generator (While Loop)
def countdown(start):
    result = []
    while start > 0:
        result.append(start)
        start -= 1
    result.append("Liftoff!")
    return result

# Exercise 5: Vowel Counter (Loop + Conditional)
def count_vowels(text):
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)

# --- Test Results ---
if __name__ == "__main__":
    print("Exercise 1 (Even/Odd):", check_even_odd(4), "|", check_even_odd(7))
    print("Exercise 2 (Grades):", get_grade(95), "|", get_grade(82), "|", get_grade(54))
    print("Exercise 3 (Sum 1..10):", sum_natural_numbers(10))
    print("Exercise 4 (Countdown from 5):", countdown(5))
    print("Exercise 5 (Vowels in 'Python Foundations'):", count_vowels("Python Foundations"))
    print("\nAll 5 exercises executed successfully.")
