import learningSetConfig


def main():
    while True:
        print("\nQuizbit")
        print("1. Select a saved learning set")
        print("2. Create a new learning set")
        print("3. Import a CSV")
        print("4. Quit")

        choice = input("Choose an option: ").strip()

        if choice == "1":
            learningSetConfig.select_learning_set()
        elif choice == "2":
            learningSetConfig.create_learning_set()
        elif choice == "3":
            learningSetConfig.import_learning_set()
        elif choice == "4":
            print("Goodbye!")
            break
        else:
            print("Please choose a number from 1 to 4.")


main()
