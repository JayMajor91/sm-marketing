#!/usr/bin/env python3
"""
Simple API for Cortez to update Kanban board programmatically
Usage: python3 kanban_api.py move_task "Task Title" doing
"""

import json
import sys
import os
from datetime import datetime

KANBAN_DATA_PATH = "/home/clawd/.openclaw/workspace/kanban/tasks.json"

def load_tasks():
    """Load tasks from local storage simulation file"""
    if os.path.exists(KANBAN_DATA_PATH):
        with open(KANBAN_DATA_PATH, 'r') as f:
            return json.load(f)
    return []

def save_tasks(tasks):
    """Save tasks to local storage simulation file"""
    with open(KANBAN_DATA_PATH, 'w') as f:
        json.dump(tasks, f, indent=2)

def find_task_by_title(tasks, title):
    """Find task by title (fuzzy match)"""
    title_lower = title.lower()
    for task in tasks:
        if title_lower in task['title'].lower():
            return task
    return None

def move_task(title, new_column):
    """Move a task to a different column"""
    tasks = load_tasks()
    task = find_task_by_title(tasks, title)
    
    if not task:
        print(f"❌ Task not found: {title}")
        return False
    
    old_column = task.get('column', 'unknown')
    task['column'] = new_column
    task['moved'] = datetime.now().isoformat()
    
    save_tasks(tasks)
    print(f"✅ Moved '{task['title']}' from {old_column} → {new_column}")
    return True

def add_task(title, priority='medium', description='', column='todo'):
    """Add a new task"""
    tasks = load_tasks()
    
    new_task = {
        'id': int(datetime.now().timestamp() * 1000),
        'title': title,
        'description': description,
        'priority': priority,
        'column': column,
        'created': datetime.now().isoformat()
    }
    
    tasks.append(new_task)
    save_tasks(tasks)
    print(f"✅ Added task: {title} ({priority} priority)")
    return True

def list_tasks():
    """List all tasks"""
    tasks = load_tasks()
    
    for column in ['todo', 'doing', 'done']:
        column_tasks = [t for t in tasks if t.get('column') == column]
        print(f"\n📋 {column.upper()} ({len(column_tasks)} tasks):")
        for task in column_tasks:
            priority_emoji = {'high': '🔴', 'medium': '🟠', 'low': '🟢'}.get(task['priority'], '⚪')
            print(f"  {priority_emoji} {task['title']}")

def main():
    if len(sys.argv) < 2:
        print("Usage:")
        print("  python3 kanban_api.py list")
        print("  python3 kanban_api.py move_task 'Task Title' doing")
        print("  python3 kanban_api.py add_task 'New Task' high 'Description'")
        return
    
    command = sys.argv[1]
    
    if command == 'list':
        list_tasks()
    elif command == 'move_task' and len(sys.argv) >= 4:
        move_task(sys.argv[2], sys.argv[3])
    elif command == 'add_task' and len(sys.argv) >= 3:
        priority = sys.argv[4] if len(sys.argv) > 4 else 'medium'
        description = sys.argv[5] if len(sys.argv) > 5 else ''
        add_task(sys.argv[2], priority, description)
    else:
        print("❌ Invalid command or arguments")

if __name__ == '__main__':
    main()