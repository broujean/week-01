"""Week 1 exercises: Python fundamentals.

Complete each function below. Remove the `raise NotImplementedError`
line and write your code. Run the tests with:  python -m pytest
"""


def c_to_f(celsius):
    """Convert Celsius to Fahrenheit and return the result.

    Example: c_to_f(100) -> 212.0
    """
    return celsius * 9 / 5 + 32
print(c_to_f(100))  # Example usage



def f_to_c(fahrenheit):
    """Convert Fahrenheit to Celsius and return the result.

    Example: f_to_c(32) -> 0.0
    """
    return (fahrenheit - 32) * 5 / 9
print(f_to_c(32))  # Example usage


def receipt_total(subtotal, tax_rate, tip_rate):
    """Return the receipt total, rounded to 2 decimals.

    Tax and tip are both calculated on the subtotal. Rates are decimals,
    so 8% tax is 0.08 and a 15% tip is 0.15.

    Example: receipt_total(100, 0.08, 0.15) -> 123.0
    """
    tax = subtotal * tax_rate
    tip = subtotal * tip_rate
    return round(subtotal + tax + tip, 2)
print(receipt_total(100, 0.08, 0.15))  # Example usage

def initials(full_name):
    """Return the initials of a full name, each followed by a dot.

    Use the first letter of each word, in upper case.

    Example: initials("Rene Kouakou") -> "R.K."
    """
    letters = []
    for name in full_name.split():
        letters.append(name[0].upper() + ".")
    return "".join(letters)
print(initials("Rene Kouakou"))  # Example usage


def reverse_word(word):
    """Return the word spelled backwards.

    Example: reverse_word("python") -> "nohtyp"
    """
    return word[::-1]
print(reverse_word("python"))  # Example usage


def count_vowels(text):
    """Return how many vowels (a, e, i, o, u) are in the text.

    Upper-case and lower-case vowels both count.

    Example: count_vowels("Hello") -> 2
    """
    total = 0
    for letter in text.lower():
        if letter in "aeiou":
            total += 1
    return total
print(count_vowels("Hello"))  # Example usage