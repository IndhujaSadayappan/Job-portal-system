from app import app
from models import db, User
from sqlalchemy import text

# Replace this with the email you want to check
EMAIL_TO_CHECK = "indhujavs82@gmail.com"

with app.app_context():
    # Check database name
    result = db.session.execute(text("SELECT DATABASE()")).scalar()
    print("Backend connected to DB:", result)

    # Check number of users
    count = db.session.execute(text("SELECT COUNT(*) FROM users")).scalar()
    print("Backend users count:", count)

    # Check a specific user
    user = User.query.filter_by(email=EMAIL_TO_CHECK).first()
    if user:
        print(f"Backend found user: ID={user.id}, Email={user.email}, Role={user.role}")
    else:
        print(f"Backend: No user found with email {EMAIL_TO_CHECK}")
