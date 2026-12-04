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

def start_learning_session(questions):
    if not questions:
        print("The learning set is empty.")
        return

    size = choose_session_size(len(questions))
    order = choose_question_order()
    selected = select_session_questions(questions, size, order)
    remaining = selected.copy()

    while remaining:
        pair = remaining[0]
        print("\n" + pair[0])

        while True:
            answer = input("Your answer: ").strip()

            if answer.lower() == "/quit":
                return

            if answer:
                break

            print("Please enter an answer.")

        if check_answer(answer, pair[1]):
            print("Correct!")
            remaining.pop(0)
        else:
            print(f"Incorrect. The correct answer is: {pair[1]}")
            remaining.append(remaining.pop(0))

    print("\nSession completed!")

def check_answer(answer, stored_answer):
    return answer.strip().lower() == stored_answer.strip().lower()