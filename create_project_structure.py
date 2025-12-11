import os

# Use current directory as root
project_name = "./"  # empty = current folder

# Folder structure
folders = [
    "routes",
    "templates"
]

# Files to create with optional default content
files = {
    "app.py": "# Main Flask app\n\nfrom flask import Flask\n\napp = Flask(__name__)\n\n@app.route('/')\ndef home():\n    return 'Project Management Tool Running...'\n\nif __name__ == '__main__':\n    app.run(debug=True)\n",
    "config.py": "# Configuration file for Flask and PostgreSQL\n\nclass Config:\n    SQLALCHEMY_DATABASE_URI = 'postgresql://postgres:password@localhost:5432/projectdb'\n    SQLALCHEMY_TRACK_MODIFICATIONS = False\n    SECRET_KEY = 'secret123'\n",
    "models.py": "# SQLAlchemy models\n\nfrom flask_sqlalchemy import SQLAlchemy\n\ndb = SQLAlchemy()\n",
    "requirements.txt": "Flask>=3.0.2\nFlask_SQLAlchemy>=3.1.1\npsycopg2-binary>=2.9.9\n",
    "routes/__init__.py": "# Init for routes package\n",
    "routes/project_routes.py": "# Project routes placeholder\n",
    "routes/task_routes.py": "# Task routes placeholder\n",
    "routes/comment_routes.py": "# Comment routes placeholder\n",
    "templates/index.html": "<!-- Index page template -->\n<!DOCTYPE html>\n<html><body><h1>Welcome to Project Management Tool</h1></body></html>\n",
    "templates/projects.html": "<!-- Projects template -->\n<!DOCTYPE html>\n<html><body><h1>Projects Page</h1></body></html>\n",
    "templates/tasks.html": "<!-- Tasks template -->\n<!DOCTYPE html>\n<html><body><h1>Tasks Page</h1></body></html>\n",
}


# Create folders
for folder in folders:
    path = os.path.join(project_name, folder)
    os.makedirs(path, exist_ok=True)
    print(f"Created folder: {path}")

# Create files
for filepath, content in files.items():
    full_path = os.path.join(project_name, filepath)
    # Ensure parent folder exists
    os.makedirs(os.path.dirname(full_path), exist_ok=True)
    with open(full_path, "w") as f:
        f.write(content)
    print(f"Created file: {full_path}")

print("\n✅ Project structure created in current directory successfully!")
