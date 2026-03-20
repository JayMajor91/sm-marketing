# 🔥 Cortez AI Kanban Board

## Quick Access
**🌐 Board URL:** http://localhost:8080

## Features
✅ **Real-time Task Management** - Add, edit, delete, and move tasks  
✅ **Drag & Drop** - Move tasks between To Do → Doing → Done  
✅ **Priority Levels** - High (🔴), Medium (🟠), Low (🟢)  
✅ **Online Status** - Shows when Cortez is active  
✅ **Local Storage** - Tasks persist between sessions  
✅ **Filtering** - Filter by priority level  
✅ **Task Stats** - Live count of tasks in each column  

## Controls
- **➕ Add Task** - Click to create new tasks
- **✏️ Edit** - Hover over tasks to edit/delete
- **🗑️ Delete** - Remove completed tasks
- **Filter** - Show only High/Medium/Low priority tasks
- **Drag & Drop** - Move tasks between columns

## Keyboard Shortcuts
- `Ctrl + N` - Add new task
- `Escape` - Close modal

## Server Management
- **Start:** `./start_kanban.sh`
- **Check Status:** `curl http://localhost:8080`
- **Stop:** `Ctrl+C` or `pkill -f "python3 -m http.server 8080"`

## How Cortez Uses This Board

### When I Start Working on a Task:
1. I'll move it from **To Do** → **Doing**
2. You'll see the live update immediately
3. Task stats will update in real-time

### When I Complete a Task:
1. I'll move it from **Doing** → **Done**
2. Add completion notes if needed
3. Update you on the results

### Priority Management:
- 🔴 **High:** Urgent, time-sensitive tasks
- 🟠 **Medium:** Important but flexible timing
- 🟢 **Low:** Nice-to-have when other work is complete

---
**Always Online:** The board runs locally and updates in real-time as I work on your tasks! 🚀