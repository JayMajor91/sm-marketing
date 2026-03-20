let data = {
  columns: {}
};

// Load data from server
async function loadData() {
  const response = await fetch('/api/tasks');
  data = await response.json();
  renderBoard();
}

// Save data to server
async function saveData() {
  await fetch('/api/tasks', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify(data)
  });
}

// Render the board
function renderBoard() {
  const board = document.getElementById('board');
  board.innerHTML = '';

  Object.values(data.columns).forEach(column => {
    const columnEl = document.createElement('div');
    columnEl.className = 'column';
    columnEl.innerHTML = `
      <div class="column-header">${column.title}</div>
      <div class="tasks" data-column-id="${column.id}"></div>
    `;
    
    const tasksContainer = columnEl.querySelector('.tasks');
    
    column.tasks.forEach((task, index) => {
      const taskEl = createTaskElement(task, column.id, index);
      tasksContainer.appendChild(taskEl);
    });

    // Drag over event for column
    tasksContainer.addEventListener('dragover', handleDragOver);
    tasksContainer.addEventListener('drop', handleDrop);
    tasksContainer.addEventListener('dragleave', handleDragLeave);

    board.appendChild(columnEl);
  });
}

// Create task element
function createTaskElement(task, columnId, index) {
  const taskEl = document.createElement('div');
  taskEl.className = 'task';
  taskEl.draggable = true;
  taskEl.dataset.columnId = columnId;
  taskEl.dataset.taskIndex = index;
  
  taskEl.innerHTML = `
    <div class="task-content">${escapeHtml(task.content)}</div>
    <button class="task-delete" onclick="deleteTask('${columnId}', ${index})">×</button>
  `;

  taskEl.addEventListener('dragstart', handleDragStart);
  taskEl.addEventListener('dragend', handleDragEnd);

  return taskEl;
}

// Escape HTML
function escapeHtml(text) {
  const div = document.createElement('div');
  div.textContent = text;
  return div.innerHTML;
}

// Drag handlers
let draggedElement = null;

function handleDragStart(e) {
  draggedElement = e.target;
  e.target.classList.add('dragging');
  e.dataTransfer.effectAllowed = 'move';
}

function handleDragEnd(e) {
  e.target.classList.remove('dragging');
  document.querySelectorAll('.tasks').forEach(col => {
    col.classList.remove('drag-over');
  });
}

function handleDragOver(e) {
  e.preventDefault();
  e.dataTransfer.dropEffect = 'move';
  e.currentTarget.classList.add('drag-over');
}

function handleDragLeave(e) {
  if (e.target.classList.contains('tasks')) {
    e.target.classList.remove('drag-over');
  }
}

function handleDrop(e) {
  e.preventDefault();
  e.currentTarget.classList.remove('drag-over');

  if (!draggedElement) return;

  const sourceColumnId = draggedElement.dataset.columnId;
  const taskIndex = parseInt(draggedElement.dataset.taskIndex);
  const targetColumnId = e.currentTarget.dataset.columnId;

  // Move task
  const task = data.columns[sourceColumnId].tasks[taskIndex];
  data.columns[sourceColumnId].tasks.splice(taskIndex, 1);
  data.columns[targetColumnId].tasks.push(task);

  saveData();
  renderBoard();
}

// Add task
document.getElementById('addTaskBtn').addEventListener('click', () => {
  const input = document.getElementById('newTaskInput');
  const select = document.getElementById('columnSelect');
  const content = input.value.trim();
  
  if (!content) return;

  const columnId = select.value;
  data.columns[columnId].tasks.push({
    id: Date.now().toString(),
    content: content
  });

  input.value = '';
  saveData();
  renderBoard();
});

// Enter key to add task
document.getElementById('newTaskInput').addEventListener('keypress', (e) => {
  if (e.key === 'Enter') {
    document.getElementById('addTaskBtn').click();
  }
});

// Delete task
function deleteTask(columnId, taskIndex) {
  if (confirm('Delete this task?')) {
    data.columns[columnId].tasks.splice(taskIndex, 1);
    saveData();
    renderBoard();
  }
}

// Initialize
loadData();
