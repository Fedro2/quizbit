import csv
import session
from pathlib import Path


SETS_FOLDER = Path(__file__).parent / "sets"


def load_learning_set(path):
    try:
        with open(path, newline="") as file:
            reader = csv.reader(file)

            if next(reader, None) != ["question", "answer"]:
                print("The CSV header must be: question,answer")
                return None

            questions = []

            for row in reader:
                if len(row) != 2:
                    print("Each row must contain a question and an answer.")
                    return None

                question = row[0].strip()
                answer = row[1].strip()

                if not question or not answer:
                    print("Questions and answers cannot be empty.")
                    return None

                if answer.lower() in ["/quit", "/restart"]:
                    print("Answers cannot be /quit or /restart.")
                    return None

                questions.append([question, answer])

            if not questions:
                print("The learning set is empty.")
                return None

            return questions

    except (OSError, UnicodeError, csv.Error, ValueError) as error:
        print("Could not load the CSV:", error)
        return None

def save_learning_set(name, questions):
    if not questions:
        print("An empty learning set cannot be saved.")
        return

    try:
        SETS_FOLDER.mkdir(exist_ok=True)
        path = SETS_FOLDER / (name + ".csv")

        with open(path, "w", newline="") as file:
            writer = csv.writer(file)
            writer.writerow(["question", "answer"])
            writer.writerows(questions)

        print("Learning set saved.")

    except OSError as error:
        print("Could not save the learning set:", error)

def select_learning_set():
    files = sorted(SETS_FOLDER.glob("*.csv"))

    if not files:
        print("There are no saved learning sets.")
        return

    for number, path in enumerate(files, start=1):
        print(f"{number}. {path.stem}")

    while True:
        choice = input("Choose a learning set: ").strip()

        try:
            number = int(choice)
        except ValueError:
            print("Please enter a listed number.")
            continue

        if 1 <= number <= len(files):
            path = files[number - 1]
            questions = load_learning_set(path)

            if questions is not None:
                learning_set_menu(path.stem, questions)

            return

        print("Please enter a listed number.")

def enter_question_and_answer():
    while True:
        question = input("Question: ").strip()

        if question:
            break

        print("The question cannot be empty.")

    while True:
        answer = input("Answer: ").strip()

        if not answer:
            print("The answer cannot be empty.")
        elif answer.lower() in ["/quit", "/restart"]:
            print("This answer is reserved for a session command.")
        else:
            return [question, answer]


def add_question(questions):
    qa = enter_question_and_answer()
    questions.append(qa)
    print("Question added.")

def select_question(questions):
    if not questions:
        print("The learning set is empty.")
        return

    for number, pair in enumerate(questions, start=1):
        print(f"{number}. Q: {pair[0]} — A: {pair[1]}")

    while True:
        choice = input("Choose a question, or press Enter to cancel: ").strip()

        if choice == "":
            return

        try:
            number = int(choice)
        except ValueError:
            print("Please enter a listed number.")
            continue

        if 1 <= number <= len(questions):
            return number - 1

        print("Please enter a listed number.")


def edit_question(questions):
    index = select_question(questions)

    if index is None:
        return

    questions[index] = enter_question_and_answer()
    print("Question updated.")

def delete_question(questions):
    index = select_question(questions)

    if index is None:
        return

    print("Question:", questions[index][0])
    print("Answer:", questions[index][1])

    while True:
        choice = input("Delete this pair? (y/n): ").strip().lower()

        if choice in ["", "y"]:
            questions.pop(index)
            print("Question deleted.")
            return
        elif choice == "n":
            print("Deletion cancelled.")
            return
        else:
            print("Please enter y or n.")

def learning_set_menu(name, questions):
    while True:
        print(f"\nLearning set: {name}")
        print("1. Start learning session")
        print("2. Add a question")
        print("3. Edit a question")
        print("4. Delete a question")
        print("5. Save")
        print("6. Return to main menu")

        choice = input("Choose an option: ").strip()

        if choice == "2":
            add_question(questions)
        elif choice == "3":
            edit_question(questions)
        elif choice == "4":
            delete_question(questions)
        elif choice == "1":
            session.start_learning_session(questions)
        elif choice == "5":
            save_learning_set(name, questions)
        elif choice == "6":
            return
        else:
            print("Please choose a number from 1 to 6.")

def choose_set_name():
    while True:
        name = input("Learning set name: ").strip()

        if not name:
            print("The name cannot be empty.")
        elif "/" in name or "\\" in name:
            print("The name cannot contain path separators.")
        elif (SETS_FOLDER / (name + ".csv")).exists():
            print("A saved set with this name already exists.")
        else:
            return name

def create_learning_set():
    name = choose_set_name()
    questions = []
    learning_set_menu(name, questions)

def import_learning_set():
    path = input("CSV file path: ").strip()
    questions = load_learning_set(path)

    if questions is None:
        return

    name = choose_set_name()
    learning_set_menu(name, questions)