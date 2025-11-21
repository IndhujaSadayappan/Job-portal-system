from flask import Blueprint, request, jsonify, session
from models import db, Job
from functools import wraps

bp = Blueprint('jobs', __name__, url_prefix='/jobs')

def employer_required(f):
    @wraps(f)
    def wrap(*args, **kwargs):
        print(f"POST DEBUG: Session keys = {list(session.keys())}, Role from session = '{session.get('role')}'")  # Add this
        if 'user_id' not in session:
            return jsonify({'error': 'Unauthorized'}), 401
        if session.get('role') != 'employer':
            print(f"POST DEBUG: Role mismatch! Got '{session.get('role')}', expected 'employer'")  # Add this
            return jsonify({'error': 'Employer only'}), 403
        return f(*args, **kwargs)
    return wrap

@bp.route('/post', methods=['POST'])
@employer_required
def post_job():
    data = request.json
    job = Job(employer_id=session['user_id'], **data)
    db.session.add(job)
    db.session.commit()
    return jsonify({'message': 'Job posted', 'id': job.id}), 201

@bp.route('/search', methods=['GET'])
def search_jobs():
    query = request.args.get('q', '')
    jobs = Job.query.filter(
        Job.title.contains(query) | Job.location.contains(query) | Job.category.contains(query)
    ).all()
    return jsonify([{'id': j.id, 'title': j.title, 'location': j.location, 'category': j.category} for j in jobs])

# ... existing code

@bp.route('/<int:job_id>', methods=['GET'])
def get_job(job_id):
    job = Job.query.get_or_404(job_id)
    return jsonify({
        'id': job.id, 'title': job.title, 'description': job.description,
        'salary': job.salary, 'location': job.location, 'category': job.category,
        'employer_id': job.employer_id
    })
