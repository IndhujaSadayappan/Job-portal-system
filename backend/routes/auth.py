from flask import Blueprint, request, jsonify, session
from models import db, User
from werkzeug.security import generate_password_hash

bp = Blueprint('auth', __name__, url_prefix='/auth')

@bp.route('/register', methods=['POST'])
def register():
    data = request.json
    print(f"Register attempt: {data}")  # Temp debug: See in terminal
    if User.query.filter_by(email=data['email']).first():
        return jsonify({'error': 'Email exists'}), 400
    user = User(email=data['email'], role=data['role'])
    user.set_password(data['password'])
    db.session.add(user)
    try:
        db.session.commit()
        print(f"User committed: ID {user.id}, Email {user.email}")  # Temp debug
        return jsonify({'message': 'Registered'}), 201
    except Exception as e:
        db.session.rollback()
        print(f"Commit failed: {e}")  # Temp debug - key for errors
        return jsonify({'error': f'Registration failed: {str(e)}'}), 500

@bp.route('/login', methods=['POST'])
def login():
    data = request.json
    user = User.query.filter_by(email=data['email']).first()
    if user and user.check_password(data['password']) and user.is_active:
        session['user_id'] = user.id
        session['role'] = user.role
        print(f"LOGIN DEBUG: DB role = '{user.role}', Session role set to = '{session['role']}'")  # Add this
        return jsonify({'message': 'Logged in', 'user_id': user.id, 'role': user.role})
    print(f"LOGIN DEBUG: Fail for email {data['email']}")  # Optional
    return jsonify({'error': 'Invalid credentials'}), 401

@bp.route('/logout', methods=['POST'])
def logout():
    session.clear()
    return jsonify({'message': 'Logged out'})