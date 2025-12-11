from setuptools import setup, find_packages

setup(
    name="SPPM-Project_Management_Software",
    version="1.0.0",
    description="A simple Flask-based Project Management Software with task assignments, timelines, progress tracking, and collaboration features.",
    author="Your Name",
    packages=find_packages(),
    include_package_data=True,
    install_requires=[
        "Flask>=3.0.2",
        "Flask_SQLAlchemy>=3.1.1",
        "psycopg2-binary>=2.9.9",
    ],
    entry_points={
        "console_scripts": [
            # Command to run your Flask app
            "run-project-manager=app:app.run"
        ]
    },
)
