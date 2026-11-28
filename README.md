# Personal Development Tracker

A Python command-line application for recording, organising, and tracking personal development activities, including learning goals, projects, and practice sessions.

The application uses object-oriented programming and JSON file storage to manage activities and preserve data between sessions.

## Features

- **Add activities:** Record a title, category, description, date, and status.
- **View activities:** Display all recorded activities.
- **Search activities:** Find activities using keywords across their titles, categories, and descriptions.
- **Update activities:** Modify an existing activity's information.
- **Delete activities:** Remove activities with confirmation.
- **Progress summary:** View activity counts grouped by status.
- **Category summary:** View activity counts grouped by category.
- **Persistent storage:** Automatically save changes to a JSON file and reload them when the application starts.
- **Data validation:** Validate loaded records, including field types, required values, categories, statuses, dates, and duplicate IDs.
- **File error handling:** Handle missing files, malformed JSON, and file-writing errors.

## Technologies

- Python 3
- JSON
- Object-oriented programming
- Python standard library

No third-party dependencies are required.

## Requirements

- Python 3.8 or newer.

## Getting Started

### 1. Clone the repository

```bash
git clone https://github.com/Spectrand11/development-tracker.git
```

### 2. Navigate into the project directory

```bash
cd development-tracker
```

### 3. Run the application

```bash
python3 main.py
```

The application will display a numbered menu. Select an option and follow the prompts.

## Menu

```text
=============================
PERSONAL DEVELOPMENT TRACKER
=============================
1. Add an activity
2. View all activities
3. Search activities
4. Update activity
5. Delete activity
6. Progress summary
7. Category summary
8. Exit
```

## Activity Information

Each activity contains:

| Field | Description |
|---|---|
| ID | Unique identifier assigned to the activity |
| Title | Name of the activity |
| Category | Learning, Project, or Practice |
| Description | Details about the activity |
| Date | Activity date in YYYY-MM-DD format |
| Status | Not Started, In Progress, or Completed |

New activities are assigned the `Not Started` status by default.

## Data Persistence

Activities are stored in `activities.json` inside the project directory.

The application:
- Loads previously saved activities when it starts.
- Saves changes after adding, updating, or deleting activities.
- Creates the data file when it does not already exist and a save occurs.
- Validates loaded records before converting them into `Activity` objects.
- Detects malformed JSON and invalid or duplicate records.

If the data file contains malformed or invalid records, the application reports an error instead of silently treating the data as an empty list.

## Project Structure

```text
development_tracker/
├── main.py          # Application entry point and CLI menu
├── activity.py      # Activity class and data model
├── tracker.py       # Activity management and summary operations
├── storage.py       # JSON serialization, loading, saving, and validation
├── activities.json  # Persistent activity data
├── .gitignore       # Files and directories excluded from Git
└── README.md         # Project documentation
```

## Limitations

- The application runs entirely in the command line.
- Data is stored locally in a JSON file.
- There is no database, authentication, or multi-user support.
- The application does not synchronise data across devices.

## Project Purpose

This project was built to strengthen practical Python skills, particularly:

- Object-oriented programming.
- Functions, modules, and code organisation.
- Lists, dictionaries, and sets.
- File handling and JSON serialization.
- Input validation and exception handling.
- Data persistence.
- Git and GitHub workflows.