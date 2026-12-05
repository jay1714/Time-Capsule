# Mini Project 4: Time Capsule – Letters to Your Future Self

A menu-driven Python program that stores messages as digital time capsules. Each capsule remains locked until its author-selected date.

## Features
1. Create a capsule with a title, message and unlock date (`DD-MM-YYYY`).
2. View all capsules, their unlock dates and `Locked` / `Ready` status.
3. Open a capsule: show its message only on or after its unlock date; otherwise show days remaining.
4. Show the locked capsule that will unlock next.
5. Save capsules to a JSON file and load them when the program starts.
6. Exit the application.

## Important rules
- A capsule becomes Ready on or after its unlock date.
- Empty titles, duplicate titles and past unlock dates are rejected.
- The lock is checked against the current date every time a capsule is opened.
- Locked messages are never displayed by any menu option.
- The saved JSON file is ordinary readable text; do not put private information in it.

## Run
Python 3.9 or later is recommended. No third-party packages are required.

```bash
python main.py
```

Run the command from this project folder. The program reads and writes `data/capsules.json`.

## Project structure
```text
Time_Capsule_Project/
├── main.py
├── capsule_manager.py
├── requirements.txt
├── data/
│   └── capsules.json
├── screenshots/
│   ├── menu_and_locked_output.png
│   ├── ready_capsule_output.png
│   └── test_results.txt
└── PROJECT_REPORT.md
```

## Sample saved capsule
The included example capsule is titled **My 4th Semester Goal**. Its message is `Build one project on my own.` and its unlock date is set 42 days after the date the project package was prepared. The program calculates the actual status from the current date when it runs.

## Testing
The screenshots and `screenshots/test_results.txt` show checks for a future locked capsule, a capsule ready on its unlock date, a past date, a wrong date format, a duplicate title, a missing JSON file and persistence after restarting.
