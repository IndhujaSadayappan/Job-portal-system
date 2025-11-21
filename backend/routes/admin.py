from flask import Blueprint, jsonify, session  # Added session
from models import db, User

bp = Blueprint('admin', __name__, url_prefix='/admin')

@bp.route('/users', methods=['GET'])
def get_users():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Admin only'}), 403
    users = User.query.all()
    return jsonify([{'id': u.id, 'email': u.email, 'role': u.role, 'active': u.is_active} for u in users])

@bp.route('/block/<int:user_id>', methods=['POST'])
def block_user(user_id):
    if session.get('role') != 'admin':
        return jsonify({'error': 'Admin only'}), 403
    user = User.query.get(user_id)
    if user:
        user.is_active = False
        db.session.commit()
        return jsonify({'message': 'User blocked'})
    return jsonify({'error': 'User not found'}), 404

@bp.route('/activities', methods=['GET'])
def get_activities():
    if session.get('role') != 'admin':
        return jsonify({'error': 'Admin only'}), 403
    # Simple recent activities: last 10 jobs + apps
    from models import Job, Application  # Import here to avoid cycle
    recent_jobs = Job.query.order_by(Job.created_at.desc()).limit(10).all()
    recent_apps = Application.query.order_by(Application.applied_at.desc()).limit(10).all()
    return jsonify({
        'jobs': [{'id': j.id, 'title': j.title, 'employer': j.employer.email, 'posted_at': j.created_at.isoformat()} for j in recent_jobs],
        'applications': [{'id': a.id, 'job_title': a.job.title, 'seeker': a.seeker.email, 'applied_at': a.applied_at.isoformat()} for a in recent_apps],
        'stats': {
            'total_users': User.query.count(),
            'total_jobs': Job.query.count(),
            'total_apps': Application.query.count()
        }
    })