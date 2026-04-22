import sys
import json
import os
from datetime import datetime

TASKS_FILE = "tasks.json"

def load_tasks():
    """Read tasks from JSON file.  Return empty list if file doesn't exist yet."""
    if not os.path.exists(TASKS_FILE):
        return []
    with open(TASKS_FILE, "r") as f:
        return json.load(f)
    
def save_tasks(tasks):
    """Write the full tasks list back to the JSON file."""
    with open(TASKS_FILE, "w") as f:
        json.dump(tasks, f, indent=2)
        
def get_next_id(tasks):
    """Find the highest existing ID and add 1. Returns 1 if no tasks yet."""
    if not tasks:
        return 1
    return max(task["id"] for task in tasks) + 1

def add_task(description):
    tasks = load_tasks()            # step 1: load existing tasks
    
    new_task = {                    # step 2: build the task dict
        "id":           get_next_id(tasks),
        "description":  description,
        "status":       "todo",
        "createdAt":    datetime.now().isoformat(),
        "updatedAt":    datetime.now().isoformat(),
    }
    
    tasks.append(new_task)          # step 3: add it to the list
    save_tasks(tasks)               # step 4: write back to file
    print(f"Task added successfully (ID: {new_task['id']})")
    
def list_tasks(status_filter=None):
    tasks = load_tasks()            # reuse the helper you already wrote
    
    # apply filter if one was given
    if status_filter:
        tasks = [t for t in tasks if t["status"] == status_filter]
        
    if not tasks:
        if status_filter:
            print(f"No tasks with status '{status_filter}'.")
        else:
            print("No tasks yet.  Add one with: python task_cli.py add \"Your task\"")
        return
    
    # print each task
    for task in tasks:
        print(f"[{task['id']}] {task['description']} ({task['status']})")
        
def delete_task(task_id):
    tasks = load_tasks()
    
    # find the task with this ID
    task_to_delete = None
    for task in tasks:
        if task["id"] == task_id:
            task_to_delete = task
            break
        
    if task_to_delete is None:
        print(f"Error: no task with ID {task_id}.")
        return
        
    tasks.remove(task_to_delete)
    save_tasks(tasks)
    print(f"Task {task_id} deleted successfully.")
    
def update_task(task_id, new_description):
    tasks = load_tasks()
    
    for task in tasks:
        if task["id"] == task_id:
            task["description"] = new_description
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} updated successfully.")
            return
        
    print(f"Error: no task with ID {task_id}.")
    
def mark_task(task_id, new_status):
    tasks = load_tasks()
    
    for task in tasks:
        if task["id"] == task_id:
            task["status"] = new_status
            task["updatedAt"] = datetime.now().isoformat()
            save_tasks(tasks)
            print(f"Task {task_id} marked as '{new_status}'.")
            return
        
    print(f"Error: no task with ID {task_id}.")
    
        
def main():
    if len(sys.argv) < 2:
        print("Usage: python task_cli.py <command> [arguments]")
        return

    action = sys.argv[1]
    
    if action == "add":
        if len(sys.argv) <3:        # guard: did they give a description?
            print("Error: please provide a task description.")
            print("Usage: python task_cli.py add \"Buy groceries\"")
            return
        description = sys.argv[2]
        add_task(description)
        
    elif action == "list":
        status_filter = sys.argv[2] if len(sys.argv) > 2 else None
        
        valid_statuses = ["todo", "in-progress", "done"]
        if status_filter and status_filter not in valid_statuses:
            print(f"Error: unknown status '{status_filter}'.")
            print(f"Valid options: {', '.join(valid_statuses)}")
            return
        
        list_tasks(status_filter)
        
    elif action == "delete":
        if len(sys.argv) < 3:
            print("Error: please provide a task ID.")
            print("Usage: python task_cli.py delete 1")
            return
        
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: task ID must be a number.")
            return
        
        delete_task(task_id)
        
    elif action == "update":
        if len(sys.argv) < 4:
            print("Error: please provide a task ID and new description.")
            print("Usage: python task_cli.py update 1 \"New description\"") # change to task_cli.py later
            return
        
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: task ID must be a number.")
            return
            
        new_description = sys.argv[3]
        update_task(task_id, new_description)
        
    elif action == "mark-in-progress":
        if len(sys.argv) < 3:
            print("Error: please provide a task ID.")
            print("Usage: python task_cli.py mark-in-progress 1")
            return
        
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: task ID must be a number.")
            return
        
        mark_task(task_id, "in-progress")
        
    elif action == "mark-done":
        if len(sys.argv) < 3:
            print("Error: please provide a task ID.")
            print("Usage: python task_cli.py mark-done 1")
            return
            
        try:
            task_id = int(sys.argv[2])
        except ValueError:
            print("Error: task ID must be number.")
            return
        
        mark_task(task_id, "done")
    else:
        print(f"Unknown command: '{action}'")
        
main()