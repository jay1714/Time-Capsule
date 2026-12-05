# Mini Project 4: Time Capsule – Letters to Your Future Self

## Problem statement
People set goals and make predictions, but often forget them before they can look back. This project develops a menu-driven Python program that stores messages as digital time capsules. Each capsule remains locked until a date chosen by its author.

## Objectives
- Apply classes, lists, dictionaries and loops to a practical problem.
- Calculate and compare dates.
- Store and retrieve data using file handling.
- Handle invalid input gracefully.

## Design and implementation
The `Capsule` class stores a title, message and unlock date. `CapsuleManager` maintains a list of capsule objects, searches by title, checks readiness and finds the next capsule to unlock. Each capsule is converted to a dictionary for JSON saving and loading. The menu loop provides the required six operations (create, view, open, next to unlock and exit; the view/open actions are separate choices as specified).

The date is stored in `DD-MM-YYYY` format. The program compares the saved unlock date with the current date whenever it displays status or opens a capsule. A locked capsule returns only the number of days remaining; its message is not returned or printed.

## Validation and persistence
The program rejects empty titles, duplicate titles (case-insensitive), empty messages, invalid dates, wrong date formats and past dates. If the saved JSON file is missing, the application starts with an empty capsule list. The JSON file is saved after creating a capsule and again on exit, so saved capsules remain after restarting.

## Test coverage
The included test results cover a future locked capsule, a ready capsule on its unlock date, invalid and past dates, duplicate titles, a missing data file and save/reload persistence. Screenshots show the menu and both locked and ready output examples.

## Limitation
As stated in the assignment, the lock works only inside the program. Anyone who opens the saved file can read the messages, so private information should not be stored.
