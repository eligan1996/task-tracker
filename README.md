# Task Tracker CLI

## Project
This project is part of the Roadmap.sh project series.
https://roadmap.sh/projects/task-tracker

## Description:  This app helps you track your tasks from the command line.  You can add, update, and delete tasks, mark them as todo, in-progress, or done, and list them filtered by status.

## Requirements: Python 3

## How to run:  
Navigate to the project folder and run any command below.
No installation required - Python 3 is all you need.

## Commands

### Add a To-do:

python3 task_cli.py add "Buy groceries"
python3 task_cli.py add "Work on budget"

### List items:

python3 task_cli.py list

### Filter lists:

python3 task_cli.py list todo
python3 task_cli.py list done
python3 task_cli.py list in-progress

### Mark list:

python3 task_cli.py mark-in-progress 1
python3 task_cli.py mark-done 2

### Update list:

python3 task_cli.py update 3 "Do laundry and iron clothes"

### Delete:

python3 task_cli.py delete 1

## Task structure in tasks.json:
{
  "id": 1,
  "description": "Buy groceries",
  "status": "todo",
  "createdAt": "2026-04-13T10:30:00.123456",
  "updatedAt": "2026-04-13T10:30:00.123456"
}

## Acknowledgements
Built with guidance and assistance from Claude.ai (Anthropic).