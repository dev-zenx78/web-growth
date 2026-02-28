import os
import logging
import threading
from datetime import datetime
from importlib import import_module
from flask import Flask, render_template, request, session, redirect, url_for, jsonify
from dotenv import load_dotenv

# database models & helpers
from models import db, User, DailyHabit
from logic.database_queries import (
    load_and_normalize_csv,
    analyze_growth,
    generate_user_summaries,
    generate_monthly_progress,
    generate_analytics_data,
)

# Load environment variables
load_dotenv()

# Configure Logging
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(name)s - %(levelname)s - %(message)s')
logger = logging.getLogger(__name__)

app = Flask(__name__)
app.secret_key = os.environ.get('FLASK_SECRET', 'dev-secret-industry-ready-change-me')

# ---------- database configuration ---------
# Default to a sqlite database inside the Flask instance directory. Any
# relative path for sqlite is resolved under ``app.instance_path`` so the
# file ends up at ``instance/growth.db``. In production we expect Render to
# provide ``DATABASE_URL``. SQLAlchemy doesn't accept the old-style
# ``postgres://`` URI, so normalize it to ``postgresql://`` if needed.

database_url = os.environ.get('DATABASE_URL', 'sqlite:///growth.db')
# psycopg2 (used by SQLAlchemy) rejects ``postgres://``; Render often supplies
# that form so convert it here.
if database_url.startswith('postgres://'):
    database_url = database_url.replace('postgres://', 'postgresql://', 1)

app.config['SQLALCHEMY_DATABASE_URI'] = database_url
app.config['SQLALCHEMY_TRACK_MODIFICATIONS'] = False

# initialize the ORM
db.init_app(app)

# ensure the instance folder exists (Flask may not create it automatically
# when running as a plain script).  this keeps sqlite URI resolutions happy.
os.makedirs(app.instance_path, exist_ok=True)

# create tables if they don't exist; safe to call on every startup
with app.app_context():
    db.create_all()


# Production security headers and session management
app.config.update(
    SESSION_COOKIE_HTTPONLY=True,
    SESSION_COOKIE_SAMESITE='Lax',
    PERMANENT_SESSION_LIFETIME=604800  # 1 week in seconds
)

# helper functions that operate against the SQL database instead of
# the old JSON store

def find_or_create_user(email, name=None):
    """Return a ``User`` row for the specified email, creating it if
    necessary.  ``name`` is optional and only used when a new record is
    created."""
    email = email.strip().lower()
    user = User.query.filter_by(email=email).first()
    if user is None:
        user = User(email=email, name=name or email.split('@')[0])
        db.session.add(user)
        db.session.commit()
    return user


def save_user_profile(user_obj):
    """Persist changes to an existing ``User`` instance (name updates, etc.)"""
    db.session.add(user_obj)
    db.session.commit()


@app.route('/health')
def health_check():
    """System health check for monitoring and orchestration."""
    return jsonify({
        "status": "healthy",
        "timestamp": datetime.now().isoformat(),
        "version": "1.0.0-pro"
    })

@app.route('/')
def index():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user = session.get('user')
    email = user.get('email')

    # Get stats for the user
    stats = {}
    user_stats = {}
    try:
        df = load_and_normalize_csv(None)
        if not df.empty:
            # Main habit averages - FILTERED BY USER
            stats = analyze_growth(user_email=email)
            
            # Leaderboard style summaries for streaks and scores
            summaries = generate_user_summaries(df)
            if email in summaries.index:
                user_stats = summaries.loc[email].to_dict()
    except Exception as e:
        print(f"Error fetching stats for {email}: {e}")

    # Ensure charts exist for this user specifically
    user_radar = f'static/radar_{email.replace("@", "_").replace(".", "_")}.png'
    user_monthly = f'static/monthly_{email.replace("@", "_").replace(".", "_")}.png'

    def _run_analysis():
        # background thread needs the application context for database access and
        # other Flask-specific utilities.  without it we'll see "working outside
        # of application context" errors in the log.
        with app.app_context():
            try:
                radar = import_module('logic.radar_chart')
                if hasattr(radar, 'generate_radar'):
                    radar.generate_radar(stats, user_radar)
                generate_monthly_progress(None, user_monthly, user_email=email)
            except Exception as e:
                print(f'Background analysis error for {email}:', e)

    t = threading.Thread(target=_run_analysis, daemon=True)
    t.start()

    return render_template('dashboard-pro.html', 
                          stats=stats, 
                          user_stats=user_stats, 
                          user=user,
                          radar_url=user_radar,
                          monthly_url=user_monthly)


@app.route('/tasks')
def tasks():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    user = session.get('user')
    email = user.get('email').strip().lower()
    already_submitted = False
    try:
        from datetime import date
        # look for any DailyHabit row for today
        u = User.query.filter_by(email=email).first()
        if u:
            today_date = date.today()
            exists = (
                DailyHabit.query
                .filter_by(user_id=u.id, date=today_date)
                .first()
            )
            if exists:
                already_submitted = True
    except Exception as e:
        print(f"Error checking submission for {email}: {e}")

    return render_template('tasks-pro.html', user=user, already_submitted=already_submitted)



@app.route('/analytics')
def analytics():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    email = session['user'].get('email')
    df = load_and_normalize_csv(None)
    
    stats = analyze_growth(user_email=email)
    analytics_data = generate_analytics_data(df, email)
    
    user_stats = {}
    try:
        if not df.empty:
            summ = generate_user_summaries(df)
            if email in summ.index:
                user_stats = summ.loc[email].to_dict()
    except Exception:
        pass
        
    return render_template('analytics-pro.html', 
                          stats=stats, 
                          user_stats=user_stats, 
                          analytics_data=analytics_data,
                          user=session.get('user'))


@app.route('/badges')
def badges():
    if 'user' not in session:
        return redirect(url_for('login'))
    
    email = session['user'].get('email')
    stats = analyze_growth(user_email=email)
    
    df = load_and_normalize_csv(None)
    user_stats = {}
    try:
        if not df.empty:
            summ = generate_user_summaries(df)
            if email in summ.index:
                user_stats = summ.loc[email].to_dict()
    except Exception:
        pass
        
    return render_template('badges-pro.html', stats=stats, user_stats=user_stats, user=session.get('user'))


@app.route('/settings')
def settings():
    if 'user' not in session:
        return redirect(url_for('login'))
    return render_template('settings-pro.html', user=session.get('user'))


@app.route('/login', methods=['GET', 'POST'])
def login():
    if request.method == 'POST':
        email = request.form.get('email')
        name = request.form.get('name') or (email.split('@')[0] if email else None)
        if not email:
            return render_template('login-pro.html', error='Email is required')

        # look up or create the user in the database
        user = find_or_create_user(email, name)

        # set session and redirect to dashboard
        session['user'] = {'email': user.email, 'name': user.name}
        return redirect(url_for('index'))

    # GET
    return render_template('login-pro.html')


@app.route('/logout')
def logout():
    session.pop('user', None)
    return redirect(url_for('login'))

@app.route('/api/save-tasks', methods=['POST'])
def save_tasks():
    """Store a day's habits in the database.

    The payload structure is unchanged from before, so the frontend does not
    need to know that we switched storage engines.
    """
    try:
        received = request.get_json()
        date_str = received.get('date')
        user_id = received.get('userId')
        if 'user' in session:
            user_id = session['user'].get('email') or user_id
        task_data = received.get('data', {})

        # locate the user record
        user = User.query.filter_by(email=user_id.strip().lower()).first()
        if not user:
            # this should never happen in normal flow, but be defensive
            user = find_or_create_user(user_id)

        # determine the date of the entry
        if date_str:
            try:
                entry_date = datetime.fromisoformat(date_str).date()
            except Exception:
                entry_date = datetime.utcnow().date()
        else:
            entry_date = datetime.utcnow().date()

        # find existing entry for today (unique constraint on user_id+date)
        habit = (
            DailyHabit.query
            .filter_by(user_id=user.id, date=entry_date)
            .first()
        )
        if not habit:
            habit = DailyHabit(user_id=user.id, date=entry_date)
        # map incoming values to booleans
        def truthy(val):
            return str(val).lower() in ['1', 'true', 'yes', 'done']

        habit.physics = truthy(task_data.get('physics'))
        habit.additional_subject = truthy(
            task_data.get('additional_subject_chemistrymaths') or task_data.get('additional')
        )
        habit.exercise = truthy(task_data.get('exercise'))
        habit.wake_up = truthy(task_data.get('wake_up') or task_data.get('wake'))
        # screen control stored as boolean
        habit.screen_control = truthy(task_data.get('screen_control') or task_data.get('screen'))

        # commit changes
        db.session.add(habit)
        db.session.commit()

        # regenerate visuals for the user immediately
        stats = analyze_growth(None, user_email=user.email)
        user_radar = f'static/radar_{user.email.replace("@", "_").replace(".", "_")}.png'
        user_monthly = f'static/monthly_{user.email.replace("@", "_").replace(".", "_")}.png'
        radar = import_module('logic.radar_chart')
        if hasattr(radar, 'generate_radar'):
            radar.generate_radar(stats, user_radar)
        generate_monthly_progress(None, user_monthly, user_email=user.email)

        return jsonify({"status": "success", "message": "Data saved!"}), 200

    except Exception as e:
        logger.exception("Error in save_tasks")
        return jsonify({"status": "error", "message": str(e)}), 500
@app.route('/api/historical-stats')
def historical_stats():
    if 'user' not in session:
        return jsonify({"status": "error", "message": "Unauthorized"}), 401

    user_email = session.get('user').get('email').strip().lower()

    try:
        # load_and_normalize_csv now pulls from the database
        from logic.analyze_csv import map_habit_values
        df = load_and_normalize_csv(None)
        if df.empty:
            return jsonify({"status": "success", "data": [], "averages": {}, "total_days": 0}), 200

        # Filter for user
        df_user = df[df['username'] == user_email].copy()
        if df_user.empty:
            return jsonify({"status": "success", "data": [], "averages": {}, "total_days": 0}), 200

        df_user = map_habit_values(df_user)
        total_days = len(df_user)

        # Last 7 distinct days for the line chart
        df_sorted = df_user.sort_values(by='timestamp')
        last_7_days = df_sorted.tail(7).to_dict(orient='records')

        # Format dates for charts
        for day in last_7_days:
            if 'timestamp' in day and hasattr(day['timestamp'], 'strftime'):
                day['date_label'] = day['timestamp'].strftime('%b %d')
            else:
                day['date_label'] = 'N/A'
            day['timestamp'] = str(day['timestamp'])

        # Aggregate averages for the doughnut chart
        task_cols = ['physics', 'additional_subject_chemistrymaths', 'exercise', 'wake_up', 'screen_control']
        averages = {}
        for col in task_cols:
            if col in df_user.columns:
                val = df_user[col].mean()
                averages[col] = round(val * 100, 1)
            else:
                averages[col] = 0

        return jsonify({
            "status": "success",
            "data": last_7_days,
            "averages": averages,
            "total_days": total_days
        }), 200

    except Exception as e:
        logger.exception("Error serving historical stats")
        return jsonify({"status": "error", "message": str(e)}), 500


@app.route('/profile', methods=['GET', 'POST'])
def profile():
    if 'user' not in session:
        return redirect(url_for('login'))

    current = session.get('user')
    if request.method == 'POST':
        name = request.form.get('name')
        # update stored user profile in database
        u = User.query.filter_by(email=current.get('email')).first()
        if u:
            u.name = name or u.name
            save_user_profile(u)
            session['user'] = {'email': u.email, 'name': u.name}
            return render_template('profile-pro.html', user=session['user'], saved=True)
        else:
            # fallback - shouldn't normally happen
            session['user']['name'] = name or session['user']['name']
            return render_template('profile-pro.html', user=session['user'], saved=True)

    return render_template('profile-pro.html', user=current)

@app.route('/health')
def health():
    return jsonify({"status": "healthy", "timestamp": datetime.now().isoformat()}), 200

if __name__ == '__main__':
    # Run the server
    app.run(debug=True, port=5000)