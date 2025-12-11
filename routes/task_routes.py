from flask import Blueprint, request, redirect, render_template
from models import db, Task, Project

task_routes = Blueprint("task_routes", __name__)

# Show tasks and add form
@task_routes.route("/", methods=["GET", "POST"])
def tasks():
    if request.method == "POST":
        project_id = request.form["project_id"]
        title = request.form["title"]
        assigned_to = request.form.get("assigned_to")
        status = request.form.get("status", "Pending")
        progress = request.form.get("progress", 0)
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        task = Task(
            project_id=project_id,
            title=title,
            assigned_to=assigned_to,
            status=status,
            progress=progress,
            start_date=start_date,
            end_date=end_date
        )
        db.session.add(task)
        db.session.commit()
        return redirect("/tasks")
    
    tasks = Task.query.all()
    projects = Project.query.all()
    return render_template("tasks.html", tasks=tasks, projects=projects)
