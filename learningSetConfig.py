import csv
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
    print("Selecting a saved learning set is not available yet.")


def create_learning_set():
    print("Creating a new learning set is not available yet.")


def import_learning_set():
    print("Importing a CSV is not available yet.")