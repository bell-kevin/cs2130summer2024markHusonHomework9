# Kevin Bell
# Homework 9 - Program - Functions: Identifying Properties
# CS 2130
# Dr. Mark Huson
# File: cs2130kevinBellHomework9.py
# This program takes a set of ordered pairs as input, representing a function, 
# and determines whether the function is valid, one-to-one, onto, and/or a bijection.

def check_function(pairs):
    domain = set(range(1, 6))
    range_set = set(range(1, 6))
    values = [pair[1] for pair in pairs]
    keys = [pair[0] for pair in pairs]

    print("Function described by:")
    for pair in pairs:
        print(f"f({pair[0]}) = {pair[1]}")
    print()

    # Check if function is valid
    if set(keys).issubset(domain) and set(values).issubset(range_set) and len(keys) == len(set(keys)):
        print("This function is a valid function.")
        valid = True
    else:
        print("This function is not a valid function.")
        valid = False

    if valid:
        # Check if function is one-to-one
        if len(set(values)) == len(values):
            print("This function is a one-to-one function.")
        else:
            print("This function is not a one-to-one function.")

        # Check if function is onto
        if set(values) == range_set:
            print("This function is onto.")
        else:
            print("This function is not onto.")

        # Check if function is a bijection
        if len(set(values)) == len(values) and set(values) == range_set:
            print("This function is a bijection.")
        else:
            print("This function is not a bijection.")
    print()

def main():
    while True:
        try:
            n = int(input("Please enter the number of paired values as an integer: "))
            if 0 <= n <= 5:
                break
            print("The number must be 0-5 please enter again.")
        except ValueError:
            print("Invalid input. Please enter an integer.")
    pairs = []
    for i in range(n):
        while True:
            try:
                pair = input(f"Please enter ordered pair {i}: ")
                x, y = map(int, pair.split())
                pairs.append((x, y))
                break
            except ValueError:
                print("Invalid input. Please enter two integers separated by a space.")
    print()  # This will print an empty line
    check_function(pairs)

if __name__ == "__main__":
    main()