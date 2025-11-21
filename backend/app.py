from flask import Flask, session, jsonify
from config import Config
from models import db
from flask_session import Session
from flask_mail import Mail
from flask_cors import CORS
from functools import wraps

app = Flask(__name__)
app.config.from_object(Config)
db.init_app(app)
Session(app)
mail = Mail(app)

# CORS setup (single call, with credentials)
CORS(app, supports_credentials=True, origins=['http://localhost:3000'])

# Define login_required decorator
def login_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        if 'user_id' not in session:
            return jsonify({'error': 'Unauthorized'}), 401
        return f(*args, **kwargs)
    return wrap

# Import routes AFTER creating app and decorator
from routes import auth, jobs, applications, profiles, admin
# No notifications import here - avoid cycle; import relatively where used

# Register blueprints only
app.register_blueprint(auth.bp)
app.register_blueprint(jobs.bp)
app.register_blueprint(applications.bp)
app.register_blueprint(profiles.bp)
app.register_blueprint(admin.bp)

if __name__ == '__main__':
    with app.app_context():
        db.drop_all()  # Ensures clean slate (optional now)
        db.create_all()  # Creates only plural tables from models
    app.run(debug=True)