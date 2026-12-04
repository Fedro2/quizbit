def choose_session_size(total):
    while True:
        choice = input(
            f"How many questions? (1-{total}, Enter for all): "
        ).strip()

        if choice == "":
            return total

        try:
            number = int(choice)
        except ValueError:
            print("Please enter a whole number.")
            continue

        if 1 <= number <= total:
            return number

        print(f"Please choose a number from 1 to {total}.")