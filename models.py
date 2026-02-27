from datetime import datetime
from flask_sqlalchemy import SQLAlchemy

# Global SQLAlchemy object for the application
# to be initialised in app.py with `db.init_app(app)`
db = SQLAlchemy()


class User(db.Model):
    __tablename__ = 'users'
    id = db.Column(db.Integer, primary_key=True)
    email = db.Column(db.String(255), unique=True, nullable=False, index=True)
    name = db.Column(db.String(255), nullable=True)
    password_hash = db.Column(db.String(255), nullable=True)
    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    habits = db.relationship('DailyHabit', backref='user', lazy='dynamic')

    def __repr__(self):
        return f"<User {self.email}>"


class DailyHabit(db.Model):
    __tablename__ = 'daily_habits'
    id = db.Column(db.Integer, primary_key=True)
    user_id = db.Column(db.Integer, db.ForeignKey('users.id'), nullable=False, index=True)
    date = db.Column(db.Date, nullable=False, index=True)

    # habit booleans
    physics = db.Column(db.Boolean, default=False)
    additional_subject = db.Column(db.Boolean, default=False)
    exercise = db.Column(db.Boolean, default=False)
    wake_up = db.Column(db.Boolean, default=False)
    screen_control = db.Column(db.Boolean, default=False)

    created_at = db.Column(db.DateTime, default=datetime.utcnow)

    __table_args__ = (
        db.UniqueConstraint('user_id', 'date', name='uix_user_date'),
    )

    def __repr__(self):
        return f"<DailyHabit user_id={self.user_id} date={self.date}>"