import random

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

def choose_question_order():
    while True:
        print("\n1. File order")
        print("2. Random order")

        choice = input("Choose question order: ").strip()

        if choice in ["1", "2"]:
            return choice

        print("Please choose 1 or 2.")


def select_session_questions(questions, size, order):
    selected = questions.copy()

    if order == "2":
        random.shuffle(selected)

    return selected[:size]

def show_summary(correct, incorrect, total):
    attempts = correct + incorrect
    accuracy = 0.0

    if attempts > 0:
        accuracy = correct / attempts * 100

    print("\nSession summary")
    print(f"Correct attempts: {correct}")
    print(f"Incorrect attempts: {incorrect}")
    print(f"Total attempts: {attempts}")
    print(f"Questions mastered: {correct}")
    print(f"Questions remaining: {total - correct}")
    print(f"Accuracy: {accuracy:.1f}%")

def start_learning_session(questions):
    if not questions:
        print("The learning set is empty.")
        return

    size = choose_session_size(len(questions))
    order = choose_question_order()
    selected = select_session_questions(questions, size, order)
    remaining = selected.copy()

    correct = 0
    incorrect = 0

    print("\nEnter /quit to leave or /restart to start again.")

    while remaining:
        print(
            f"\nMastered: {correct}/{size} | "
            f"Remaining: {len(remaining)}/{size}"
        )

        pair = remaining[0]
        print(pair[0])
        answer = input("Your answer: ").strip()

        if answer.lower() == "/quit":
            show_summary(correct, incorrect, size)
            return

        if answer.lower() == "/restart":
            remaining = selected.copy()

            if order == "2":
                random.shuffle(remaining)

            correct = 0
            incorrect = 0
            print("Session restarted.")
            continue

        if not answer:
            print("Please enter an answer.")
            continue

        if check_answer(answer, pair[1]):
            print("Correct!")
            correct += 1
            remaining.pop(0)
        else:
            print(f"Incorrect. The correct answer is: {pair[1]}")
            incorrect += 1
            remaining.append(remaining.pop(0))

    print("\nSession completed!")
    show_summary(correct, incorrect, size)

def check_answer(answer, stored_answer):
    return answer.strip().lower() == stored_answer.strip().lower()