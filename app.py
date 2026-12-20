from flask import Flask, render_template, request, redirect, url_for
from database.db import init_db, get_tasks, add_task, delete_task, update_task

app = Flask(__name__)

init_db()

@app.route("/")
def index():
    tasks = get_tasks()
    return render_template("index.html", tasks=tasks)

@app.route("/add", methods=["GET", "POST"])
def add():
    if request.method == "POST":
        title = request.form.get("title", "").strip()
        description = request.form.get("description", "").strip()

        if title:
            add_task(title, description)

        return redirect(url_for("index"))

    return render_template("add_task.html")

@app.route("/delete/<int:task_id>")
def delete(task_id):
    delete_task(task_id)
    return redirect(url_for("index"))

@app.route("/complete/<int:task_id>")
def complete(task_id):
    update_task(task_id)
    return redirect(url_for("index"))

if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        port=5000,
        debug=False
    )
