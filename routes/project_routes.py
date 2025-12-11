from flask import Blueprint, request, redirect, render_template
from models import db, Project

project_routes = Blueprint("project_routes", __name__)

# Show all projects and add form
@project_routes.route("/", methods=["GET", "POST"])
def projects():
    if request.method == "POST":
        title = request.form["title"]
        description = request.form.get("description")
        start_date = request.form.get("start_date")
        end_date = request.form.get("end_date")

        project = Project(
            title=title,
            description=description,
            start_date=start_date,
            end_date=end_date
        )
        db.session.add(project)
        db.session.commit()
        return redirect("/projects")
    
    projects = Project.query.all()
    return render_template("projects.html", projects=projects)
