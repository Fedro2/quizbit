# 🧠💡 Quizbit – Learning Set Project (Console)

Quizbit is a student project for the Programming Foundations course at FHNW, BSc BIT. It is a Python terminal application for creating, managing, and studying learning sets stored as CSV files. It uses only Python's standard library.

## 📝 Analysis

### Problem

Students need to practise questions and answers when preparing for exams. Reading notes alone makes it difficult to check whether they can recall an answer without looking it up. They also need to organise learning material and revisit questions they have answered incorrectly.

### Scenario

A student creates a learning set in Quizbit or loads questions and short answers from a CSV file. They select a saved set, choose a session size and question order, and answer questions in the terminal. Quizbit checks each answer against its predefined answer and repeats missed questions until the selected questions have all been answered correctly. A progress summary shows the result. Sets can also be edited, and sessions can be restarted or ended early.

## 👤 User Roles

| Role | Description |
| --- | --- |
| Learner | Studies sets, answers questions, and uses feedback and progress summaries to practise recall. |
| Set creator | Creates and maintains questions with predefined short answers. |

One person can act as both roles.

## 📖 User Stories

The project consists of 16 user stories. Each story has one responsible student and acceptance criteria that describe the expected behaviour.

### US-01: View a learning-progress summary

**Responsible student:** Anis

**As** a learner, **I want** to see my progress and a session summary, **so that** I can understand how much I have learned and which questions remain.

**Acceptance criteria**

- During a session, show the number of questions mastered and remaining out of the selected session size.
- On completion or quitting, show correct attempts, incorrect attempts, total attempts, questions mastered, questions remaining, and accuracy.
- Given two questions are answered correctly after one incorrect attempt, the summary shows 2 mastered, 0 remaining, 3 attempts, and 66.7% accuracy.
- If no answers have been submitted, show 0 attempts and 0.0% accuracy. Blank answers and commands do not count as attempts.

---

### US-02: View and select learning sets

**Responsible student:** Pedro

**As** a learner, **I want** to see all saved learning sets and select one, **so that** I can study or edit my chosen topic.

**Acceptance criteria**

- Display saved CSV sets as an alphabetically sorted, numbered list starting at 1.
- Selecting a listed number opens that set and displays its available actions.
- If there are no sets, display a message and return to the main menu. Invalid numbers or text display an error and allow another selection.

---

### US-03: Create a new learning set

**Responsible student:** Julia

**As** a set creator, **I want** to create a named learning set, **so that** I can organise questions for a particular topic.

**Acceptance criteria**

- Entering an available name opens an empty set that can be filled with questions.
- Reject empty names, names containing path separators, and names already used by another saved set; ask for a different name.
- Creating a set does not change existing sets. The new set is kept in memory until explicitly saved.

---

### US-04: Add questions and short answers

**Responsible student:** Julia

**As** a set creator, **I want** to add a question and its predefined short answer, **so that** I can extend a learning set with material to practise.

**Acceptance criteria**

- Entering a question and answer adds exactly one pair to the current set and displays confirmation.
- Reject empty or whitespace-only questions and answers without adding an incomplete pair.
- Remove surrounding spaces. Reject `/quit` and `/restart` as answers because they are reserved session commands.

---

### US-05: Edit questions and answers

**Responsible student:** Lana

**As** a set creator, **I want** to edit existing questions and answers, **so that** I can correct mistakes or improve the learning content.

**Acceptance criteria**

- Display numbered question-answer pairs and allow the creator to select one for editing.
- Replacing the selected question and answer changes only that pair; after saving and reopening, the replacement is still present.
- Reject invalid selection numbers and empty replacement fields. Cancelling the selection leaves the set unchanged.

---

### US-06: Delete questions

**Responsible student:** Lana

**As** a set creator, **I want** to delete a question-answer pair, **so that** I can remove material I no longer need.

**Acceptance criteria**

- Display the selected pair and request confirmation before deleting it.
- Confirming deletion in a three-pair set removes exactly the selected pair and leaves two pairs. Declining changes nothing.
- Invalid selections or confirmations allow another attempt. An empty set cannot be studied or saved over an existing set.

---

### US-07: Choose the number of questions per session

**Responsible student:** Lana

**As** a learner, **I want** to choose how many questions to practise in a session, **so that** I can adapt the session to the time I have available.

**Acceptance criteria**

- For a set of N questions, accept a whole number from 1 to N; pressing Enter selects all N questions.
- Selecting 3 questions from a ten-question set includes exactly 3 question rows in the session. Repetitions of wrong answers do not increase that selection.
- Reject 0, negative numbers, numbers greater than N, decimals, and text, then request the number again.
- Session selection leaves the full saved set unchanged. An empty set cannot start a session.

---

### US-08: Start a learning session

**Responsible student:** Julia

**As** a learner, **I want** to start a learning session for a selected set, **so that** I can practise recalling its answers.

**Acceptance criteria**

- After the learner chooses session size and order, display the first selected question and request an answer.
- Display one question at a time without revealing its stored answer before submission.
- An empty set displays a message instead of starting a session. Studying does not change the saved questions or answers.

---

### US-09: Check short answers and give feedback

**Responsible student:** Pedro

**As** a learner, **I want** my short answer compared with the predefined answer, **so that** I can receive immediate feedback on my recall.

**Acceptance criteria**

- Compare the complete entered and stored answers after trimming surrounding spaces and ignoring capitalisation.
- Given the stored answer is `def`, an input of `" DEF "` is correct; `function` or `de` is incorrect. Show the stored answer after an incorrect attempt.
- Do not assess unrestricted written responses, synonyms, or partial matches automatically.
- An empty input requests another answer for the same question. Session commands are handled separately from answer checking.

---

### US-10: Repeat incorrectly answered questions

**Responsible student:** Pedro

**As** a learner, **I want** incorrectly answered questions to appear again, **so that** I can practise until I have answered every selected question correctly.

**Acceptance criteria**

- An incorrect answer moves its question to the end of the remaining questions. A correct answer removes its question from the current session.
- Given question 1 is wrong and questions 2 and 3 are correct, question 1 appears again after question 3.
- If the last remaining question is wrong, it is asked again. Complete the session only when every selected question has been answered correctly at least once.

---

### US-11: Choose random question order

**Responsible student:** Anis

**As** a learner, **I want** to choose random question order, **so that** I practise recall without relying on a familiar sequence.

**Acceptance criteria**

- Before a session, offer file order and random order. Reject unsupported choices and request the choice again.
- File order uses the first requested number of questions in their stored order. Random order shuffles the set and selects the requested number of question rows without selecting a row twice.
- Randomising does not change the saved set. A one-question set still works; random order may match the original order by chance.

---

### US-12: Restart a learning session

**Responsible student:** Anis

**As** a learner, **I want** to restart an ongoing learning session, **so that** I can practise its selected questions again from the beginning.

**Acceptance criteria**

- Entering `/restart` at an answer prompt resets mastered questions and all attempt counters.
- The same selected questions return to the session. File order is preserved, or the selected questions are shuffled again if random order was chosen.
- Restarting before the first answer works. The command ignores capitalisation and surrounding spaces and does not change the saved set.

---

### US-13: Start the app and navigate the main menu

**Responsible student:** Pedro

**As** a user, **I want** a main menu when I start Quizbit, **so that** I can access its features.

**Acceptance criteria**

- Starting the program displays a numbered main menu.
- The menu offers selecting a saved learning set, creating a new set, importing a CSV, and quitting.
- Selecting an option calls the corresponding feature.
- Invalid input displays a message and asks for another selection.
- After finishing or leaving a feature, the main menu appears again.
- The selected set menu offers studying, adding, editing, deleting, saving, and returning to the main menu.
- Leaving a learning session returns to the selected set menu.
- Selecting Quit in the main menu ends the application.

---

### US-14: Load learning sets from CSV

**Responsible student:** Anis

**As** a learner, **I want** saved questions and answers to be loaded from CSV, **so that** I can use existing learning material in the app.

**Acceptance criteria**

- A CSV with the header `question,answer` and at least one valid pair loads into memory.
- Each data row must contain exactly two fields. Trim surrounding spaces and reject empty questions or answers and the reserved answers `/quit` and `/restart`, ignoring capitalisation.
- Reject an empty file, an incorrect header, a header-only file, or an invalid row without opening the set menu.
- File-opening and reading errors display a message and return no learning set instead of starting a session.

---

### US-15: Save learning sets to CSV

**Responsible student:** Pedro

**As** a set creator, **I want** to explicitly save my current learning set, **so that** I can reopen my questions and changes later.

**Acceptance criteria**

- Choosing Save writes the header `question,answer` followed by the current pairs to `sets/<name>.csv`.
- Saving an existing set replaces its stored contents with the current pairs.
- Reject an empty set before writing, leaving an existing saved file unchanged.
- A successful save displays confirmation. A file-system error displays an error message.
- Adding, editing, or deleting questions does not save automatically.

---

### US-16: Import a CSV as a learning set

**Responsible student:** Pedro

**As** a set creator, **I want** to import a separate CSV file, **so that** I can use prepared questions without entering each pair manually.

**Acceptance criteria**

- Main-menu option 3 requests a file path and loads it using the same validation as saved sets.
- An invalid or unreadable file displays an error.
- A valid import requests an available set name using the same name validation as creating a set, then opens the set menu with the imported pairs.
- Importing leaves the source file unchanged.
- Choosing Save later writes the imported set under its chosen name in the `sets` folder.

---

### Use cases

- Select, create, and maintain learning sets
- Load, save, and import CSV learning sets
- Choose session size and question order
- Practise short answers and receive immediate feedback
- Repeat missed questions and view session progress
- Restart a session


## ✅ Features and Requirements

The application implements the following requirements:

### 1. Interactive App (Console Input)

Users interact through numbered terminal menus and text prompts. They can create and edit sets, select a set, choose session size and order, answer questions, and view feedback and summaries. Commands allow restarting or quitting a learning session.

### 2. Data Validation

The application checks menu and question numbers, rejects empty questions and answers, and requires the session size to be a whole number within the selected set's size. Set names cannot be empty, contain path separators, or duplicate another saved name. Invalid input displays an explanatory message and allows another attempt. CSV loading rejects missing fields, invalid headers, unreadable files, and empty sets without starting a session.

Answer checking compares only predefined short answers. It ignores capitalisation and surrounding spaces and otherwise requires a full match; it does not evaluate unrestricted written responses.

### 3. File Processing

Learning sets are read from and written to CSV files using Python's built-in `csv` module. Creating or editing a set and choosing Save writes its question-answer pairs to the saved-sets folder. Reopening the file loads the saved content. Importing loads a separate CSV file without changing the original. Failed saves show an error and keep the current edits available for another attempt.

## 🚀 Installation and Usage

### Requirements and starting the app

Install Git and Python 3. Quizbit uses only Python's standard library.

Clone the repository and start the app from a terminal:

```bash
git clone https://github.com/Fedro2/quizbit.git
cd quizbit
python3 main.py
```

### Main menu

| Option | Action |
| --- | --- |
| 1. Select a saved learning set | List the CSV sets in `sets/` and enter a listed number to open one. |
| 2. Create a new learning set | Enter an unused name without `/` or `\`, then add questions through the set menu. Enter the name without the `.csv` extension, which is added when saving. |
| 3. Import a CSV | Enter a CSV file path, then choose an unused name for the imported set. |
| 4. Quit | End the application. |

### Working with a set

The set menu offers starting a learning session, adding a question, editing a pair, deleting a pair, saving, and returning to the main menu. Editing and deletion first display numbered pairs. Press Enter at the pair-selection prompt to cancel. Deletion accepts `y` or Enter as confirmation and `n` as cancellation.

Choose **5. Save** to keep new questions or changes. Returning to the main menu discards unsaved changes when the current set is left; there is no automatic save or unsaved-changes warning. An empty set cannot be saved or studied.

For a first session, choose main-menu option 1, select the included `testLearningSet`, and choose set-menu option 1.

### Studying

1. Enter the number of questions to practise, or press Enter for the whole set.
2. Choose file order or random order.
3. Answer each displayed question. Answers must match the stored answer, ignoring capitalisation and surrounding spaces.
4. Incorrect answers reveal the stored answer and put the question at the end of the remaining list. Correct answers remove it from the session.
5. Finish all selected questions to see the summary, or enter `/quit` at an answer prompt to see the summary and return to the set menu.

Enter `/restart` at an answer prompt to restart the same selection with zero attempts and zero mastered questions. Random sessions reshuffle that selection. Commands ignore capitalisation and surrounding spaces. Blank answers request another answer without counting as attempts. Session results are displayed in the terminal and are not saved to a progress file.

### CSV format and importing

The first row must be exactly `question,answer`. Each later row contains one question and one answer:

```csv
question,answer
What is 1+1?,2
Which keyword defines a Python function?,def
```
Questions and answers cannot be blank, and answers cannot be `/quit` or `/restart`.

At the import prompt, enter an absolute path or a path relative to the terminal's current folder. Save explicitly to create that named set in `sets/`; importing does not modify the original file.

## ⚙️ Implementation

### Project structure

```text
quizbit/
├── main.py                   # Starts the app and handles the main menu
├── learningSetConfig.py      # CSV files, set management, and set menu
├── session.py                # Session selection, answer loop, and summary
├── sets/
│   └── testLearningSet.csv   # Included example learning set
├── README.md
└── .gitignore
```

The app uses functions, lists, loops, and three standard-library modules: `csv` reads and writes CSV files, `pathlib.Path` handles file paths, and `random` shuffles question lists. There are no external dependencies.

### `main.py`: entry point and navigation

`main.py` imports `learningSetConfig` and calls `main()` at the end of the file. `main()` repeatedly displays the four main-menu options and reads the choice with `input()`. It calls `select_learning_set()`, `create_learning_set()`, or `import_learning_set()` for options 1 to 3. When a function returns, the main menu appears again. Option 4 ends the loop; unsupported input displays a message and keeps the loop running.

### `learningSetConfig.py`: files and set management

This file imports `csv`, `Path`, and `session`. `SETS_FOLDER` points to the `sets` folder beside the Python files, so saved-set storage does not depend on the terminal's current folder.

| Function | How it works and what it calls |
| --- | --- |
| `load_learning_set(path)` | Opens a CSV with `csv.reader()`, validates the header and each pair, trims spaces, and returns a list of pairs. Invalid data or a caught reading error returns `None`, which callers check before opening the set menu. |
| `save_learning_set(name, questions)` | Rejects empty sets, creates the storage folder if needed, and writes the header and pairs with `csv.writer()`. Displays success or a file-system error. |
| `select_learning_set()` | Sorts the saved CSV paths, displays numbered names, validates the selected number, and calls `load_learning_set()`. A valid result is passed to `learning_set_menu()`. |
| `choose_set_name()` | Repeats the name prompt until the name is nonblank, contains no path separators, and has no existing saved file. Used by creation and import. |
| `create_learning_set()` | Gets a name from `choose_set_name()`, creates an empty list, and passes both to the set menu. No file is created at this point. |
| `enter_question_and_answer()` | Requests nonblank question and answer text, trims spaces, rejects reserved command answers, and returns one pair. Used by adding and editing. |
| `add_question(questions)` | Calls `enter_question_and_answer()` and appends the returned pair. |
| `select_question(questions)` | Displays numbered pairs and returns the selected zero-based list index. Enter or an empty set returns `None`. Used by editing and deletion. |
| `edit_question(questions)` | Uses `select_question()` and replaces only that index with a pair from `enter_question_and_answer()`. Cancellation leaves the list unchanged. |
| `delete_question(questions)` | Uses `select_question()`, displays the pair, and removes it only after confirmation. |
| `import_learning_set()` | Requests a source path, calls `load_learning_set()`, then `choose_set_name()` and `learning_set_menu()` when loading succeeds. |
| `learning_set_menu(name, questions)` | Repeatedly routes set-menu choices to the editing functions, `save_learning_set()`, or `session.start_learning_session()`. Returning exits this menu and hands control back to `main()`. |

A learning set is a list of pairs, for example:

```python
questions = [["What is 1+1?", "2"], ["Python function keyword?", "def"]]
```

The editing functions receive this same list and change it in memory. Persistence is a separate action: only `save_learning_set()` writes those changes to disk. The loader returns `None` on failure to distinguish a rejected file from a valid list.

### `session.py`: selecting questions and running the session

| Function | How it works and what it calls |
| --- | --- |
| `choose_session_size(total)` | Accepts a whole number from 1 to the available count; Enter selects all questions. Invalid input repeats the prompt. |
| `choose_question_order()` | Returns `"1"` for file order or `"2"` for random order, repeating the prompt for unsupported choices. |
| `select_session_questions(questions, size, order)` | Copies the full list, shuffles that copy for random order, and returns its first `size` rows. Each original row can be selected only once. |
| `check_answer(answer, stored_answer)` | Uses `strip()` and `lower()` on both values and compares the complete strings, returning `True` or `False`. |
| `show_summary(correct, incorrect, total)` | Displays attempts, mastered and remaining counts, and accuracy. Uses 0.0% when there have been no attempts. |
| `start_learning_session(questions)` | Rejects an empty set, calls the three selection functions, and runs the answer loop. Handles blank input and commands before calling `check_answer()`, updates counters and the remaining list, and calls `show_summary()` on completion or quitting. |

`selected` stores the session's original question selection. `remaining` is a separate copy used as a queue: the session always asks `remaining[0]`. A correct answer removes it with `pop(0)`. An incorrect answer moves it to the end with `append(pop(0))`. Copying the lists is enough because the session does not edit the contents of any question-answer pair.

| Step | Remaining questions |
| --- | --- |
| Start with three selected questions | Q1, Q2, Q3 |
| Q1 answered incorrectly | Q2, Q3, Q1 |
| Q2 answered correctly | Q3, Q1 |
| Q3 answered correctly | Q1 |
| Q1 answered correctly | Empty: session completes |

`correct` increases only when a question is removed, so it also equals the number of mastered questions. `incorrect` counts wrong attempts. Total attempts are `correct + incorrect`; accuracy is `correct / attempts * 100`. For two mastered questions after one wrong attempt, this gives three attempts and 66.7% accuracy. Blank answers and commands do not increase either counter.

Restarting copies `selected` back into `remaining`, optionally reshuffles it, and resets both counters. It does not select new rows from the full set. Quitting a session returns to the set menu; quitting the app happens separately in the main menu.

## 👥 Team & Contributions

| Student | Responsible user stories | Contribution |
| --- | --- | --- |
| Julia | US-03, US-04, US-08 | Create named sets, add question-answer pairs, start learning sessions |
| Lana | US-05, US-06, US-07 | Edit pairs, delete pairs, choose session size |
| Pedro | US-02, US-09, US-10, US-13, US-15, US-16 | Select saved sets, check answers, repeat missed questions, main menu, CSV saving and importing |
| Anis | US-01, US-11, US-12, US-14 | Progress summaries, random question order, session restart, CSV loading |

Each student is responsible for implementing and checking their assigned user stories. Team members can help one another while the named owner remains responsible for their stories. The group works together on integration, documentation, and the final presentation.

## 🔄 Team Workflow

We work directly on `main`. Each team member commits their own changes and includes the relevant user story ID in the commit message, for example `US-01: Add session summary`. We pull the latest changes before starting work and test our changes before pushing.

## Repository restart

We started this repository to rework the first implementation and bring learning-set management and quiz sessions together in one console workflow.
