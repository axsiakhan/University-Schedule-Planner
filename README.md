# University Schedule Planner

A weekly timetable and task planner for students, written in Python. It finds free time between classes and places pending tasks into it.

## Features

- Enter university hours and a weekly timetable
- View the timetable and delete entries
- Add, view and delete tasks
- Generate a schedule that assigns tasks to free slots
- Command-line and desktop (Tkinter) versions

## Requirements

Python 3.6 or later. No extra packages are needed. The desktop version uses Tkinter, which some Linux systems install separately (for example, `sudo apt install python3-tk`).

## How to run

Command-line version:

```bash
python "UniversitySchedulePlanner(Console).py"
```

Desktop version:

```bash
python "usp(gui).py"
```

## How to use

1. Enter your timetable, using 24-hour times such as `08:30`.
2. Add your tasks.
3. Generate the auto schedule.

## How scheduling works

Tasks are taken in the order they were added. Each one is given the next free slot between the university start and end times, and fills the whole slot.

## Limitations

- Data is not saved after the program closes.
- Estimated hours and days to complete are recorded but not yet used in scheduling.
- Tasks that do not fit into the available slots are left out without a warning.
- Class end times are not checked against their start times.

## Team

Aasia, Ameenah and Alishba. The Tkinter interface was built with AI assistance.
