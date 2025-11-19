console.log("main.js loaded successfully!");

document.querySelectorAll('.delete-btn').forEach(btn => {
    btn.addEventListener('click', function(event) {
        const confirmDelete = confirm("Voulez-vous vraiment supprimer cette tâche ?");
        if (!confirmDelete) {
            event.preventDefault();
        }
    });
});

const searchInput = document.getElementById('search');
const taskItems = document.querySelectorAll('.task-item');

searchInput.addEventListener('keyup', function () {
    const searchText = this.value.toLowerCase();

    taskItems.forEach(item => {
        const title = item.querySelector('.task-title').textContent.toLowerCase();
        item.style.display = title.includes(searchText) ? '' : 'none';
    });
});

const form = document.getElementById('taskForm');
const titleInput = document.getElementById('titleInput');
const errorMsg = document.getElementById('errorMsg');

form.addEventListener('submit', function(event) {
    if (titleInput.value.trim() === "") {
        event.preventDefault();
        errorMsg.textContent = "Le titre ne peut pas être vide.";
    } else {
        errorMsg.textContent = "";
    }
});