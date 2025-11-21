import os

class Config:
    SECRET_KEY = os.environ.get('SECRET_KEY') or 'your-secret-key'
    
    # MySQL URI - add port 3306 if your MySQL uses it (default)
    SQLALCHEMY_DATABASE_URI = 'mysql+pymysql://root:python@localhost:3306/job_portal'
    
    SQLALCHEMY_TRACK_MODIFICATIONS = False
    SQLALCHEMY_ECHO = True  # Temp: Logs all SQL queries to terminal for debug (remove later)
    
    SESSION_TYPE = 'filesystem'
    # Removed all MAIL_* settings