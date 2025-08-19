from flask import Flask
from flask_migrate import Migrate
from models import db
from routes import employee_bp
from config import Config

app = Flask(__name__)
app.config.from_object(Config)

# Initialize extensions
db.init_app(app)
migrate = Migrate(app, db)

# Register blueprints
app.register_blueprint(employee_bp)

@app.route("/")
def home():
    return {"message": "Welcome to Employee API"}

if __name__ == "__main__":
    app.run(debug=True)