def is_disarium(num):
    """
    Function to check if a number is a Disarium number.
    """
    digits = str(num)
    total = 0
    for i, digit in enumerate(digits):
        total += int(digit) ** (i + 1)
    return total == num

# Main program
number = int(input("Enter a number: "))
if is_disarium(number):
    print(f"{number} is a Disarium number ✅")
else:
    print(f"{number} is NOT a Disarium number ❌")
