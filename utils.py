def get_number(prompt):
    while True:  # this is to get the wanted input
        try:
            return float(input(prompt))
        except ValueError:
            print("Invalid input. Please enter a number.")
