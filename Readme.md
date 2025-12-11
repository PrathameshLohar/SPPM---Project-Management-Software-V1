# **SPPM - Project Management Software**

## **Project Overview**

**SPPM - Project Management Software** is a simple web-based application designed to help manage projects and tasks efficiently. It allows users to:

* Create and manage projects
* Add tasks to projects with assignment, status, and progress
* View all projects and tasks in a structured UI
* Store data securely in PostgreSQL

This project is built using **Python (Flask)** and **PostgreSQL**.

---

## **Features**

* Add, view, and manage **projects**
* Add, view, and manage **tasks** linked to projects
* Track task **status** and **progress**
* Browser-based UI with forms, no Postman required
* PostgreSQL backend for persistent data storage

---

## **Project Structure**

```
SPPM-Project_Management_Software/
│── app.py
│── config.py
│── models.py
│── routes/
│    ├── project_routes.py
│    ├── task_routes.py
│    └── comment_routes.py
│
│── templates/
│    ├── index.html
│    ├── projects.html
│    └── tasks.html
│
└── requirements.txt
```

---

## **Technologies Used**

* **Backend:** Python, Flask, Flask SQLAlchemy
* **Database:** PostgreSQL
* **Frontend:** HTML templates with forms
* **Python Packages:**

  * Flask
  * Flask-SQLAlchemy
  * psycopg2

---

## **Installation and Setup**

1. **Clone the repository:**

```bash
git clone <your-repo-url>
cd SPPM-Project_Management_Software
```

2. **Create a virtual environment and install dependencies:**

```bash
python -m venv venv
venv\Scripts\activate   # Windows
source venv/bin/activate  # Linux/Mac
pip install -r requirements.txt
```

3. **Set up PostgreSQL database:**

* Create a database named `projectdb`
* Update `config.py` with your PostgreSQL credentials:

```python
SQLALCHEMY_DATABASE_URI = "postgresql://<username>:<password>@localhost:5432/projectdb"
```

4. **Run the Flask app:**

```bash
python app.py
```

5. **Open your browser:**

* Home: [http://127.0.0.1:5000](http://127.0.0.1:5000)
* Projects: [http://127.0.0.1:5000/projects](http://127.0.0.1:5000/projects)
* Tasks: [http://127.0.0.1:5000/tasks](http://127.0.0.1:5000/tasks)

---

## **Usage**

1. Navigate to **Projects** page to add new projects.
2. Navigate to **Tasks** page to add tasks linked to projects.
3. View all projects and tasks in the lists.

---

## **Future Enhancements**

* Add **update/delete functionality** for tasks and projects
* Add **comments** on tasks
* Visualize tasks on a **Gantt chart**
* Improve UI with **Bootstrap** for responsive design

---

## **License**

This project is developed for educational purposes.
