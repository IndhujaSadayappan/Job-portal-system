from flask import Blueprint, request, jsonify, session, send_file
from models import db, Application
from werkzeug.utils import secure_filename
from routes.jobs import employer_required  # Reuse from jobs.py
import os

bp = Blueprint('applications', __name__, url_prefix='/applications')
UPLOAD_FOLDER = 'uploads'
os.makedirs(UPLOAD_FOLDER, exist_ok=True)

@bp.route('/apply/<int:job_id>', methods=['POST'])
def apply(job_id):
    if session.get('role') != 'seeker':
        return jsonify({'error': 'Seeker only'}), 403
    data = request.form
    file = request.files.get('resume')
    note = data['note']
    resume_path = None
    if file and file.filename:
        filename = secure_filename(file.filename)
        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)
        resume_path = path
    app = Application(seeker_id=session['user_id'], job_id=job_id, note=note, resume_path=resume_path)
    db.session.add(app)
    db.session.commit()
    # Removed email send
    return jsonify({'message': 'Applied'}), 201

@bp.route('/employer/<int:job_id>', methods=['GET'])
@employer_required
def get_applications_for_job(job_id):
    apps = Application.query.filter_by(job_id=job_id).all()
    return jsonify([{
        'id': a.id, 'seeker_id': a.seeker_id, 'note': a.note,
        'applied_at': a.applied_at.isoformat(), 'viewed': a.viewed,
        'resume_path': a.resume_path,
        'seeker_email': a.seeker.email
    } for a in apps])