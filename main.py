# main.py

from inputs import get_inputs
from calculator import add_numbers

while True:  # Start infinite loop
    num1, num2 = get_inputs()         # Step 1: Get inputs from user
    add_numbers(num1, num2)           # Step 2: Add and show result
    again = input("Do you want to add more numbers? (yes/no): ")  # Step 3: Ask to continue
    if again.lower() != "yes":        # Step 4: Exit if not yes
        print("Goodbye!")
        break
