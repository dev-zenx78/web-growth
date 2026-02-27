import os
import pandas as pd
from datetime import datetime, timedelta
import json
import matplotlib.pyplot as plt

# Use non-interactive backend for thread safety in Flask
import matplotlib
matplotlib.use('Agg')

from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import letter
from reportlab.lib.utils import ImageReader
from .weekly_report import generate_weekly_report
from .radar_chart import plot_radar_chart

CSV_PATH = "form_data/growth_data.csv"


def analyze_growth(file_path, user_email=None):
    """Load and summarize habit averages for dashboard charts.

    Returns a dict of habit -> percentage (0-100).
    """
    df = load_and_normalize_csv(file_path)
    if df.empty:
        return {}
    
    if user_email:
        df = df[df['username'] == user_email.strip().lower()]
        
    if df.empty:
        return {}

    # Normalize habit values to 0/1 and compute daily scores
    df = map_habit_values(df)
    df = calculate_daily_scores(df)

    habit_cols = ['physics', 'additional_subject_chemistrymaths', 'exercise', 'wake_up', 'screen_control']
    stats = {}
    for col in habit_cols:
        if col in df.columns:
            # average as percentage
            stats[col.replace('_', ' ').title()] = round(df[col].mean() * 100, 2)

    return stats


def validate_and_clean_data(df):
    # Check for duplicates based on timestamp and username
    initial_rows = len(df)
    df = df.drop_duplicates(subset=['timestamp', 'username'], keep='first')
    if len(df) < initial_rows:
        print(f"⚠️ Removed {initial_rows - len(df)} duplicate rows")
    
    # Validate timestamps (ensure they are valid dates)
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
    invalid_dates = df['timestamp'].isna().sum()
    if invalid_dates > 0:
        print(f"⚠️ Dropped {invalid_dates} rows with invalid timestamps")
        df = df.dropna(subset=['timestamp'])
    
    # Clean usernames: strip whitespace, but keep case-sensitive as per your instruction
    df['username'] = df['username'].str.strip()
    
    # Flag potential username typos (simple check for similar names)
    usernames = df['username'].unique()
    for user in usernames:
        similar = [u for u in usernames if u != user and u.lower() in user.lower() or user.lower() in u.lower()]
        if similar:
            print(f"⚠️ Potential typo for {user}: similar usernames {similar}")
    
    # Check for missing values in key columns
    key_cols = ['username', 'timestamp', 'physics', 'additional_subject_chemistrymaths', 'exercise', 'wake_up', 'screen_control']
    missing = df[key_cols].isnull().sum()
    if missing.any():
        print(f"⚠️ Missing values in key columns: {missing[missing > 0].to_dict()}")
    
    return df

def generate_analytics_data(df, user_email):
    """Generate time-series and categorical data for analytics charts."""
    user_df = df[df['username'] == user_email.strip().lower()].copy()
    if user_df.empty:
        return {
            'progress': [],
            'categories': {'Academic': 0, 'Physical': 0, 'Mental': 0},
            'weeklyPattern': [0] * 7,
            'habitPerformance': []
        }

    user_df = map_habit_values(user_df)
    habit_cols = ['physics', 'additional_subject_chemistrymaths', 'exercise', 'wake_up', 'screen_control']
    
    # 1. Progress Over Time (Last 30 Days)
    user_df['date'] = user_df['timestamp'].dt.date
    daily = user_df.groupby('date')[habit_cols].max()
    daily['completion_rate'] = daily.mean(axis=1) * 100
    
    today = datetime.now().date()
    date_range = [today - timedelta(days=i) for i in range(29, -1, -1)]
    progress = []
    for d in date_range:
        rate = daily.loc[d, 'completion_rate'] if d in daily.index else 0
        progress.append({'date': d.strftime('%b %d'), 'rate': round(rate, 1)})

    # 2. Categories (Academic, Physical, Mental)
    categories = {
        'Academic': round(daily[['physics', 'additional_subject_chemistrymaths']].mean().mean() * 100, 1),
        'Physical': round(daily['exercise'].mean() * 100, 1),
        'Mental': round(daily[['wake_up', 'screen_control']].mean().mean() * 100, 1)
    }

    # 3. Weekly Pattern (Mon-Sun)
    user_df['weekday'] = user_df['timestamp'].dt.weekday # 0=Mon, 6=Sun
    weekly = user_df.groupby('weekday')[habit_cols].max().mean(axis=1) * 100
    weekly_pattern = [round(weekly.get(i, 0), 1) for i in range(7)]

    # 4. Habit Performance
    habit_perf = []
    names = {
        'physics': 'Physics Mastery',
        'additional_subject_chemistrymaths': 'Science/Math Focus',
        'exercise': 'Physical Peak',
        'wake_up': 'Early Riser',
        'screen_control': 'Mindful Tech'
    }
    for col in habit_cols:
        rate = round(daily[col].mean() * 100, 1) if col in daily.columns else 0
        habit_perf.append({'name': names[col], 'rate': rate})

    return {
        'progress': progress,
        'categories': categories,
        'weeklyPattern': weekly_pattern,
        'habitPerformance': habit_perf
    }

def load_and_normalize_csv(path=None):
    """Return a cleaned DataFrame of habit logs.

    When *path* is provided the function behaves as the legacy CSV loader.
    When *path* is ``None`` (the value used by the Flask app after the
    database migration) the data is pulled from the SQL database instead.
    """
    if path is None:
        # fetch from SQLAlchemy models rather than reading a file
        try:
            from models import db, DailyHabit, User

            query = (
                db.session.query(
                    DailyHabit.date.label('timestamp'),
                    User.email.label('username'),
                    DailyHabit.physics,
                    DailyHabit.additional_subject,
                    DailyHabit.exercise,
                    DailyHabit.wake_up,
                    DailyHabit.screen_control,
                )
                .join(User, DailyHabit.user_id == User.id)
            )
            rows = query.all()
            if not rows:
                return pd.DataFrame()

            df = pd.DataFrame([r._asdict() for r in rows])
            # convert date column to datetime so downstream logic works
            df['timestamp'] = pd.to_datetime(df['timestamp'])
        except Exception as e:
            print(f"❌ Error loading data from database: {e}")
            return pd.DataFrame()
    else:
        try:
            df = pd.read_csv(path)
        except Exception as e:
            print(f"❌ Error loading CSV: {e}")
            return pd.DataFrame()

        # Normalize columns: lower, strip, replace space with _, remove ( ) / . , etc.
        df.columns = (
            df.columns
            .str.strip()
            .str.lower()
            .str.replace(" ", "_")
            .str.replace(r"[()/.,\n:]", "", regex=True)
        )
        # Map specific variations to stable names
        rename_dict = {
            "username_use_same_username_always_it_is_case_sensitive_so_keep_that_also_in_mind": "username",
            "physics_45_minutes_is_minimum": "physics",
            "additional_subject_do_any_one_out_of_chemistry_or_maths_for_at_least_45_minutes": "additional_subject_chemistrymaths",
            "additional_subject_chemistrymaths": "additional_subject_chemistrymaths", # current simple header
            "exercise_do_50_pushups_and_50_situps_or_run_2km_or_do_whatever_you_can_accept_as_doing_something_physical": "exercise",
            "wake_up__wake_up_before_600_am": "wake_up",
            "screen_control_the_wasteful_screen_time_must_be_less_than_1_hour_": "screen_control"
        }
        df = df.rename(columns=rename_dict)
        df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')
        df['username'] = df['username'].str.strip().str.lower()
        df = df.dropna(subset=['timestamp'])

    return df

def collapse_to_daily(df):
    """Collapse multiple submissions on the same date to a single daily row (max of each habit)."""
    df['date'] = pd.to_datetime(df['timestamp']).dt.date
    habit_cols = ['physics','additional_subject_chemistrymaths','exercise','wake_up','screen_control']
    daily = (
        df.groupby(['username','date'])[habit_cols]
        .max()        .reset_index()
    )
    return daily

def compute_streak_for_user(daily_df, required_cols, start_date_obj, end_date_obj, mercy_days=2):
    """
    Compute streak for one user using:
      - required_cols: list of columns that must be True on a day to count as a valid day
      - mercy_days: allowed consecutive missing days (no submissions) tolerated
    Rules:
      - A logged day with required_cols not all True breaks the streak immediately.
      - Missing days (no row) are tolerated up to mercy_days in a row.
      - If last_log is older than mercy_days relative to end_date_obj, return 0 (no visible streak).
    """
    if daily_df.empty:
        return 0
    
    # Map date -> row
    daily_df = daily_df.sort_values('date')
    daily_df['valid_day'] = daily_df[required_cols].all(axis=1)

    logged_dates = set(daily_df['date'].tolist())
    valid_dates = set(daily_df[daily_df['valid_day']]['date'].tolist())

    last_log = daily_df['date'].max()

    # If user hasn't logged within mercy_days of end, they show no active streak
    if (end_date_obj - last_log).days > mercy_days:
        return 0

    # Walk backwards from last_log day-by-day and count streak
    streak = 0
    missing_in_a_row = 0
    cur_date = last_log

    while cur_date >= start_date_obj:
        if cur_date in logged_dates:
            if cur_date in valid_dates:
                streak += 1
                missing_in_a_row = 0
            else:
                # Logged but invalid -> break streak
                break
        else:
            missing_in_a_row += 1
            if missing_in_a_row > mercy_days:
                break
        cur_date -= timedelta(days=1)
    
    return streak

def save_streak_state(streak_state, path='streaks_state.json'):
    try:
        if os.path.exists(path):
            with open(path, 'r') as f:
                existing = json.load(f)
            existing.update(streak_state)
            streak_state = existing
        with open(path, 'w') as f:
            json.dump(streak_state, f, indent=4)
        print(f"✅ Streak state saved to {path}")
    except Exception as e:
        print(f"❌ Error saving streak state: {e}")

def map_habit_values(df):
    yes_no_map = {
        "yes": 1,
        "no": 0,
        "done": 1,
        "not done": 0
    }
    
    for col in df.columns:
        if col in ['physics', 'additional_subject_chemistrymaths', 'exercise', 'wake_up', 'screen_control']:
            df[col] = df[col].astype(str).str.lower().map(yes_no_map).fillna(0).astype(int)
    
    return df

def calculate_daily_scores(df):
    # Define weights: Harder tasks = more points
    weights = {
        "physics": 2.0,        "additional_subject_chemistrymaths": 2.0,
        "exercise": 1.5,        "wake_up": 1.0,        "screen_control": 1.0    }
    
    # Calculate weighted sum
    df["daily_score"] = 0
    for col, weight in weights.items():
        df["daily_score"] += df[col] * weight
            
    return df

def calculate_academic_streak(group):
    group = group.sort_values('timestamp')
    group = group[(group['physics'] == 1) & (group['additional_subject_chemistrymaths'] == 1)]
    if group.empty:
        return 0
    group['date'] = pd.to_datetime(group['timestamp']).dt.date
    group['date_diff'] = group['date'].diff().apply(lambda x: x.days if pd.notna(x) else 0)
    group['streak_group'] = (group['date_diff'] != 1).cumsum()
    streaks = group.groupby('streak_group').size()
    return streaks.iloc[-1] if not streaks.empty else 0

def calculate_physical_streak(group):
    group = group.sort_values('timestamp')
    group = group[group['exercise'] == 1]
    if group.empty:
        return 0
    group['date'] = pd.to_datetime(group['timestamp']).dt.date
    group['date_diff'] = group['date'].diff().apply(lambda x: x.days if pd.notna(x) else 0)
    group['streak_group'] = (group['date_diff'] != 1).cumsum()
    streaks = group.groupby('streak_group').size()
    return streaks.iloc[-1] if not streaks.empty else 0

def calculate_mental_streak(group):
    group = group.sort_values('timestamp')
    group = group[(group['wake_up'] == 1) & (group['screen_control'] == 1)]
    if group.empty:
        return 0
    group['date'] = pd.to_datetime(group['timestamp']).dt.date
    group['date_diff'] = group['date'].diff().apply(lambda x: x.days if pd.notna(x) else 0)
    group['streak_group'] = (group['date_diff'] != 1).cumsum()
    streaks = group.groupby('streak_group').size()
    return streaks.iloc[-1] if not streaks.empty else 0


def generate_user_summaries(df):
    """
    Updated user summaries generator that:
      - uses a fixed competition start date
      - collapses logs to one row per user/day
      - computes three streak types with mercy for missing days
      - persists streak state to 'streaks_state.json'

    NOTE: This version fixes a KeyError when the grouped DataFrame does not contain
    the 'username' column (pandas may move the group key to group.name).
    """
    # -------------------------
    # CONFIG - adjust as required
    # -------------------------
    COMPETITION_START_DATE = "2026-02-16"   # format YYYY-MM-DD; set None to use earliest CSV date
    MERCY_DAYS = 2                          # allowed consecutive missing days tolerated in a streak
    STREAK_STATE_PATH = 'streaks_state.json'
    # -------------------------

    # Ensure timestamp is datetime (safety)
    df = df.copy()
    df['timestamp'] = pd.to_datetime(df['timestamp'], errors='coerce')

    # Map habit values and calculate scores BEFORE grouping
    df = map_habit_values(df)
    df = calculate_daily_scores(df)

    # 1) Determine competition start date
    if COMPETITION_START_DATE:
        start_date_obj = pd.to_datetime(COMPETITION_START_DATE).date()
    else:
        start_date_obj = df['timestamp'].min().date()

    # 2) Determine "current" snapshot for computation (latest CSV timestamp)
    end_date_obj = df['timestamp'].max().date()

    # 3) Competition duration (denominator for averages)
    total_competition_days = (end_date_obj - start_date_obj).days + 1
    total_competition_days = max(1, total_competition_days)  # safety

    print(f"ℹ️ Calculation Report:")
    print(f"   Competition Start: {start_date_obj}")
    print(f"   Latest Data Point: {end_date_obj}")
    print(f"   Total Days Counted: {total_competition_days}")

    # 4) Collapse original logs into one row per user/day for streak evaluation
    daily_all = collapse_to_daily(df)

    # 5) Summarize per user (note: `group` might not include 'username' column)
    def summarize_group(group):
        total_score = group['daily_score'].sum()
        average_score = total_score / total_competition_days
        
        # Compute streaks using daily data
        user_daily = daily_all[daily_all['username'] == group.name]
        academic_streak = compute_streak_for_user(user_daily, ['physics', 'additional_subject_chemistrymaths'], start_date_obj, end_date_obj, MERCY_DAYS)
        physical_streak = compute_streak_for_user(user_daily, ['exercise'], start_date_obj, end_date_obj, MERCY_DAYS)
        mental_streak = compute_streak_for_user(user_daily, ['wake_up', 'screen_control'], start_date_obj, end_date_obj, MERCY_DAYS)
        
        days_logged = len(group)
        
        return pd.Series({
            'total_score': total_score,
            'average_score': average_score,
            'days_logged': days_logged,
            'days_counted': total_competition_days,
            'academic_streak': academic_streak,
            'physical_streak': physical_streak,
            'mental_streak': mental_streak
        })

    # Run grouping and sorting
    summaries = (
        df.groupby("username")
          .apply(summarize_group, include_groups=False)
          .round(2)
          .sort_values(by="average_score", ascending=False)
    )

    # Persist streak state for each user (keeps a record separate from the CSV)
    streak_state = {}
    for u, row in summaries.iterrows():
        streak_state[u] = {
            'academic_streak': row['academic_streak'],
            'physical_streak': row['physical_streak'],
            'mental_streak': row['mental_streak'],
            'saved_on': str(datetime.now().date())
        }
    save_streak_state(streak_state, path=STREAK_STATE_PATH)

    return summaries

def plot_individual_trends(df, username):
    user_df = df[df['username'] == username].sort_values('timestamp')
    if user_df.empty:
        return None
    
    title = f'Daily Score Trends for {username}'
    color = '#3b82f6'
    
    fig, ax = plt.subplots()
    ax.plot(user_df['timestamp'], user_df['daily_score'], marker='o', color=color)
    ax.set_xlabel('Date')
    ax.set_ylabel('Daily Score')
    ax.set_title(title)
    plt.xticks(rotation=45)
    plt.tight_layout()
    os.makedirs('data/individual_images', exist_ok=True)
    filename = f'data/individual_images/{username.replace("@","_").replace(".","_")}_trends.png'
    plt.savefig(filename)
    plt.close()
    return filename



# Legacy competition race plotting removed.


def generate_monthly_progress(file_path, output_path, user_email=None):
    """Generate a monthly progress line chart from the CSV and save to output_path."""
    try:
        df = load_and_normalize_csv(file_path)
        if df.empty:
            return None
            
        if user_email:
            df = df[df['username'] == user_email.strip().lower()]
            
        if df.empty:
            print(f"⚠️ No data found for user {user_email} for monthly progress")
            return None
    except Exception as e:
        print(f"⚠️ Could not read CSV for monthly progress: {e}")
        return None

    # Map habit values to numeric
    df = map_habit_values(df)
    
    # Compute daily_score
    df = calculate_daily_scores(df)

    # Group by month and compute mean daily_score
    df['month'] = df['timestamp'].dt.to_period('M')
    monthly = df.groupby('month')['daily_score'].mean().reset_index()
    if monthly.empty:
        print("⚠️ No monthly data to plot")
        return None

    # Prepare plotting
    months = monthly['month'].astype(str).tolist()
    scores = monthly['daily_score'].tolist()

    plt.figure(figsize=(10,5))
    plt.plot(months, scores, marker='o', linewidth=2, color='#3b82f6')
    plt.title('Monthly Average Daily Score')
    plt.xlabel('Month')
    plt.ylabel('Average Daily Score')
    plt.grid(True, linestyle='--', alpha=0.4)
    plt.xticks(rotation=45)
    plt.tight_layout()

    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    plt.savefig(output_path)
    plt.close()
    print(f"✅ Monthly progress chart saved to {output_path}")
    return output_path






# Legacy PDF report generation and main execution block removed.
