from flask_sqlalchemy import SQLAlchemy
from werkzeug.security import generate_password_hash, check_password_hash
from datetime import datetime

db = SQLAlchemy()

class User(db.Model):
    __tablename__ = 'users'  # Plural
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False)
    password_hash = db.Column(db.String(255), nullable=False)
    role = db.Column(db.Enum('seeker', 'employer', 'admin'), default='seeker', nullable=False)
    is_active = db.Column(db.Boolean, default=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    def set_password(self, password):
        self.password_hash = generate_password_hash(password)

    def check_password(self, password):
        return check_password_hash(self.password_hash, password)

class Profile(db.Model):
    __tablename__ = 'profiles'  # Plural
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), unique=True)  # Plural FK
    skills = db.Column(db.Text)
    experience = db.Column(db.Text)
    education = db.Column(db.Text)
    resume_path = db.Column(db.String(500))
    user = db.relationship('User', backref=db.backref('profile', uselist=False))

class Job(db.Model):
    __tablename__ = 'jobs'  # Plural
    id = db.Column(db.Integer, primary_key=True)
    employer_id = db.Column(db.Integer, db.ForeignKey('users.id'))  # Plural FK
    title = db.Column(db.String(255), nullable=False)
    description = db.Column(db.Text)
    salary = db.Column(db.Float)
    location = db.Column(db.String(255))
    category = db.Column(db.String(100))
    created_at = db.Column(db.DateTime, default=datetime.utcnow)
    employer = db.relationship('User', backref='jobs')

class Application(db.Model):
    __tablename__ = 'applications'  # Plural
    id = db.Column(db.Integer, primary_key=True)
    seeker_id = db.Column(db.Integer, db.ForeignKey('users.id'))  # Plural FK
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'))  # Plural FK
    resume_path = db.Column(db.String(500))
    note = db.Column(db.Text)
    applied_at = db.Column(db.DateTime, default=datetime.utcnow)
    viewed = db.Column(db.Boolean, default=False)
    seeker = db.relationship('User', foreign_keys=[seeker_id])
    job = db.relationship('Job')

class SavedJob(db.Model):
    __tablename__ = 'saved_jobs'  # Plural
    id = db.Column(db.Integer, primary_key=True)
    seeker_id = db.Column(db.Integer, db.ForeignKey('users.id'))  # Plural FK
    job_id = db.Column(db.Integer, db.ForeignKey('jobs.id'))  # Plural FK
    saved_at = db.Column(db.DateTime, default=datetime.utcnow)