from flask import Flask, render_template
from config import Config
from models import db
from routes.project_routes import project_routes
from routes.task_routes import task_routes
from routes.comment_routes import comment_routes

# Initialize Flask app
app = Flask(__name__)
app.config.from_object(Config)

# Initialize database
db.init_app(app)

# Register blueprints
app.register_blueprint(project_routes, url_prefix="/projects")
app.register_blueprint(task_routes, url_prefix="/tasks")
app.register_blueprint(comment_routes, url_prefix="/comments")

# Home route
@app.route("/")
def home():
    return render_template("index.html")


if __name__ == "__main__":
    # Use app context to create tables before starting the server
    with app.app_context():
        db.create_all()
    app.run(debug=True)
