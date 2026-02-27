Deployment instructions
=======================

Docker (recommended)
--------------------

Build the image locally and run:

```bash
docker build -t main_growth:latest .
docker run -p 5000:5000 --name main_growth main_growth:latest
```

Or with docker-compose:

```bash
docker-compose up --build
```

The app will be available at http://localhost:5000/.

Heroku
------

1. Ensure you have the Heroku CLI installed and you're logged in.
2. Create an app: `heroku create`
3. Commit your code and push to Heroku: `git push heroku main`

Heroku will detect Python, install dependencies from `requirements.txt`, and use the `Procfile` to run `gunicorn`.

Notes & tips
-----------
- The application now uses a relational database via SQLAlchemy instead of
  CSV/JSON files.  Set `DATABASE_URL` in your environment (see `.env.example`).
  SQLite is fine for development (e.g. `sqlite:///growth.db`) but you can
  also point to a PostgreSQL database for production.
- After deploying the new code, run `python migrate_data.py` once inside the
  container or virtual environment to import existing data from
  `form_data/users.json` and `form_data/growth_data.csv` into the database.
- If your app writes files to `static/`, consider using persistent storage (S3) for production.
- Ensure environment variables and secrets are set in your chosen platform.
- If you need HTTPS in front of the app behind a reverse proxy, configure your host accordingly.
