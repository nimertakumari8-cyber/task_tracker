const API = "http://127.0.0.1:5000/tasks";

async function loadTasks() {
    const res = await fetch(API);
    const data = await res.json();

    document.getElementById("taskList").innerHTML =
        data.map(t =>
            `<li>
                ${t.title} - ${t.status}
                <button onclick="deleteTask(${t.id})">X</button>
            </li>`
        ).join("");
}

async function addTask() {
    const title = document.getElementById("title").value;
    const description = document.getElementById("desc").value;

    await fetch(API + "/", {
        method: "POST",
        headers: {"Content-Type": "application/json"},
        body: JSON.stringify({
            title,
            description,
            user_id: 1
        })
    });

    loadTasks();
}

async function deleteTask(id) {
    await fetch(`${API}/${id}`, { method: "DELETE" });
    loadTasks();
}

async function filterTasks(status) {
    const res = await fetch(`${API}?status=${status}`);
    const data = await res.json();

    document.getElementById("taskList").innerHTML =
        data.map(t => `<li>${t.title} - ${t.status}</li>`).join("");
}

loadTasks();