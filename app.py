from flask import Flask, render_template, request, redirect
import sqlite3

app = Flask(__name__)

DB_FILE = "tasks.db"

def init_db():
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute('''
        CREATE TABLE IF NOT EXISTS tasks (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            title TEXT NOT NULL,
            done BOOLEAN NOT NULL DEFAULT 0,
            priority TEXT NOT NULL DEFAULT 'normale'
        )
    ''')
    conn.commit()
    conn.close()

def get_all_tasks():
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks")
    rows = cursor.fetchall()
    conn.close()
    return [dict(row) for row in rows]

def add_task(title, priority):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("INSERT INTO tasks (title, done, priority) VALUES (?, 0, ?)", (title, priority))
    conn.commit()
    conn.close()

def mark_task_done(task_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET done = 1 WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def delete_task(task_id):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("DELETE FROM tasks WHERE id = ?", (task_id,))
    conn.commit()
    conn.close()

def get_task_by_id(task_id):
    conn = sqlite3.connect(DB_FILE)
    conn.row_factory = sqlite3.Row
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM tasks WHERE id = ?", (task_id,))
    row = cursor.fetchone()
    conn.close()
    return dict(row) if row else None

def update_task(task_id, title, priority):
    conn = sqlite3.connect(DB_FILE)
    cursor = conn.cursor()
    cursor.execute("UPDATE tasks SET title = ?, priority = ? WHERE id = ?", (title, priority, task_id))
    conn.commit()
    conn.close()


init_db()

@app.route("/")
def home():
    tasks = get_all_tasks()
    return render_template("index.html", tasks=tasks)

@app.post("/add") 
def add():
    title = request.form.get("title")
    title = None if title == "" else title
    priority = request.form.get("priority", "normale")
    
    if title is None:
        return "Le titre n'est pas requis", 401
    else:
        add_task(title, priority)
    return redirect("/")

@app.route('/done/<int:task_id>')
def mark_done(task_id):
    mark_task_done(task_id)
    return redirect('/')

@app.route('/delete/<int:task_id>')
def delete(task_id):
    delete_task(task_id)
    return redirect("/")

@app.route('/edit/<int:task_id>')
def edit(task_id):
    task = get_task_by_id(task_id)
    return render_template("edit.html", task=task)

@app.post('/update/<int:task_id>')
def update(task_id):
    title = request.form.get("title")
    priority = request.form.get("priority", "normale")
    
    if title == "" or title is None:
        return "Le titre n'est pas requis", 401
    
    update_task(task_id, title, priority)
    return redirect("/")

if __name__ == "__main__":
    app.run(debug=True)