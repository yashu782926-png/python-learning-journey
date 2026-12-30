
let tasks = JSON.parse(localStorage.getItem("tasks")) || [];

const taskInput = document.getElementById("taskInput");
const addTaskBtn = document.getElementById("addTaskBtn");
const taskList = document.getElementById("taskList");

// Save tasks
function saveTasks() {
    localStorage.setItem("tasks", JSON.stringify(tasks));
}

// Add a task
function addTask() {
    const taskName = taskInput.value.trim();

    if (taskName === "") {
        alert("Please enter a task!");
        return;
    }

    tasks.push({
        task: taskName,
        status: "Pending"
    });

    taskInput.value = "";

    saveTasks();
    displayTasks();
}

// Display tasks
function displayTasks() {
    taskList.innerHTML = "";

    tasks.forEach((task, index) => {
        const taskItem = document.createElement("div");

        taskItem.innerHTML = `
            <p>${task.task} - ${task.status}</p>

            <button onclick="completeTask(${index})">
                Complete
            </button>

            <button onclick="deleteTask(${index})">
                Delete
            </button>
        `;

        taskList.appendChild(taskItem);
    });

    updateDashboard();
}

// Mark as completed
function completeTask(index) {
    tasks[index].status = "Completed";

    saveTasks();
    displayTasks();
}

// Delete a task
function deleteTask(index) {
    tasks.splice(index, 1);

    saveTasks();
    displayTasks();
}

// Update dashboard
function updateDashboard() {
    document.getElementById("totalTasks").textContent =
        tasks.length;

    document.getElementById("pendingTasks").textContent =
        tasks.filter(task => task.status === "Pending").length;

    document.getElementById("completedTasks").textContent =
        tasks.filter(task => task.status === "Completed").length;
}

// Add button event
addTaskBtn.addEventListener("click", addTask);

// Display saved tasks when page opens
displayTasks();
