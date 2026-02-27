"""One‑time migration helper that moves the existing JSON/CSV data into
the new relational schema using SQLAlchemy.  Run with ``python migrate_data.py``
from the project root once after setting ``DATABASE_URL`` in your environment.

The script is idempotent; it will not duplicate rows if it is executed more than
once (it checks for existing users and habits by unique keys).
"""

import os
import json
from datetime import datetime

import pandas as pd

from app import app
from models import db, User, DailyHabit
from logic.analyze_csv import load_and_normalize_csv


def migrate_users(json_path='form_data/users.json'):
    if not os.path.exists(json_path):
        print(f"no user file found at {json_path}, skipping")
        return

    with open(json_path, 'r') as f:
        try:
            data = json.load(f)
        except Exception as e:
            print(f"failed to parse {json_path}: {e}")
            return

    for u in data:
        email = u.get('email', '').strip().lower()
        if not email:
            continue
        existing = User.query.filter_by(email=email).first()
        if existing:
            continue
        created_at = None
        try:
            created_at = datetime.fromisoformat(u.get('created_at'))
        except Exception:
            created_at = datetime.utcnow()
        user = User(email=email, name=u.get('name'), created_at=created_at)
        db.session.add(user)
    db.session.commit()
    print("users migrated")


def migrate_habits(csv_path='form_data/growth_data.csv'):
    if not os.path.exists(csv_path):
        print(f"no CSV file found at {csv_path}, skipping")
        return

    # reuse existing loader so we apply the same normalizations
    df = load_and_normalize_csv(csv_path)
    if df.empty:
        print("CSV contained no rows after normalization; nothing to migrate")
        return

    for _, row in df.iterrows():
        email = row.get('username')
        if not email:
            continue
        user = User.query.filter_by(email=email).first()
        if not user:
            # create stub record so we can keep the data; name unknown
            user = User(email=email)
            db.session.add(user)
            db.session.flush()

        entry_date = row.get('timestamp')
        if hasattr(entry_date, 'date'):
            entry_date = entry_date.date()
        # check existing habit for that day
        existing = (
            DailyHabit.query
            .filter_by(user_id=user.id, date=entry_date)
            .first()
        )
        if existing:
            # update by OR-ing values so we don't lose previous truths
            existing.physics = existing.physics or bool(row.get('physics'))
            existing.additional_subject = existing.additional_subject or bool(row.get('additional_subject_chemistrymaths'))
            existing.exercise = existing.exercise or bool(row.get('exercise'))
            existing.wake_up = existing.wake_up or bool(row.get('wake_up'))
            existing.screen_control = existing.screen_control or bool(row.get('screen_control'))
        else:
            dh = DailyHabit(
                user_id=user.id,
                date=entry_date,
                physics=bool(row.get('physics')),
                additional_subject=bool(row.get('additional_subject_chemistrymaths')),
                exercise=bool(row.get('exercise')),
                wake_up=bool(row.get('wake_up')),
                screen_control=bool(row.get('screen_control')),
            )
            db.session.add(dh)
    db.session.commit()
    print("habits migrated")


def main():
    print("starting migration")
    with app.app_context():
        db.create_all()
        migrate_users()
        migrate_habits()
    print("migration complete")


if __name__ == '__main__':
    main()
