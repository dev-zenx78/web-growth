"""Database initialization helper for Render deployment.

Run this script once after provisioning the PostgreSQL instance to create the
required tables. It simply imports the Flask app and the SQLAlchemy ``db``
object and invokes ``create_all`` inside an application context.
"""

from models import db

# Import the application factory to ensure the app is initialized.
# ``app`` lives in the top-level module so a simple import works.
from app import app


def main():
    with app.app_context():
        db.create_all()
        print("✅ Database tables created.")


if __name__ == '__main__':
    main()
