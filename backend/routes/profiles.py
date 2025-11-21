from flask import Blueprint, request, jsonify, session
from models import db, Profile
from werkzeug.utils import secure_filename
import os

bp = Blueprint('profiles', __name__, url_prefix='/profiles')
UPLOAD_FOLDER = 'uploads'

@bp.route('/update', methods=['POST'])
def update_profile():
    if session.get('role') != 'seeker':
        return jsonify({'error': 'Seeker only'}), 403
    data = request.form
    file = request.files.get('resume')
    profile = Profile.query.filter_by(user_id=session['user_id']).first() or Profile(user_id=session['user_id'])
    profile.skills = data['skills']
    profile.experience = data['experience']
    profile.education = data['education']
    if file:
        filename = secure_filename(file.filename)
        path = os.path.join(UPLOAD_FOLDER, filename)
        file.save(path)
        profile.resume_path = path
    db.session.add(profile)
    db.session.commit()
    return jsonify({'message': 'Profile updated'})

@bp.route('/download/<int:user_id>')
def download_resume(user_id):
    # For employers to download; add auth check
    profile = Profile.query.filter_by(user_id=user_id).first()
    if profile and profile.resume_path:
        return send_file(profile.resume_path)
    return jsonify({'error': 'No resume'}), 404