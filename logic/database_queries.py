"""Helpers for querying the new SQL database and producing the same
analytics that used to be driven by a CSV file.

Most of the heavy lifting (streaks, habit mapping, daily-score, etc.) lives
in ``logic/analyze_csv.py`` so we import the pieces we reuse.  The core change
is that instead of reading rows from a CSV we pull them from the
``DailyHabit`` table via SQLAlchemy and convert them into a pandas DataFrame
with the same column names expected by the existing routines.

This module exports the same public API that ``analyze_csv`` used to provide
so the rest of the application (and the migration script) can continue to
call ``analyze_growth``, ``generate_user_summaries`` etc. without any other
changes.
"""

import os
from datetime import datetime
import pandas as pd

from .analyze_csv import (
    map_habit_values,
    calculate_daily_scores,
    collapse_to_daily,
    compute_streak_for_user,
    generate_user_summaries as _old_generate_user_summaries,
    generate_monthly_progress as _old_generate_monthly_progress,
    analyze_growth as _old_analyze_growth,
    generate_analytics_data as _old_generate_analytics_data,
)
from models import DailyHabit, User
from models import db


# ---------------------------------------------------------------------------
# internal helpers
# ---------------------------------------------------------------------------

def _query_to_dataframe(user_email=None):
    """Load habits from database into a pandas DataFrame matching the old CSV
    schema.

    ``user_email`` may be passed to filter rows.
    """
    query = db.session.query(DailyHabit, User).join(User)
    if user_email:
        query = query.filter(User.email == user_email.strip().lower())

    rows = query.all()
    if not rows:
        return pd.DataFrame()

    records = []
    for dh, user in rows:
        records.append({
            "timestamp": pd.to_datetime(dh.date),
            "username": user.email,
            "physics": 1 if dh.physics else 0,
            "additional_subject_chemistrymaths": 1 if dh.additional_subject else 0,
            "exercise": 1 if dh.exercise else 0,
            "wake_up": 1 if dh.wake_up else 0,
            "screen_control": 1 if dh.screen_control else 0,
        })
    df = pd.DataFrame.from_records(records)
    return df


# ---------------------------------------------------------------------------
# public API mimicking analyze_csv
# ---------------------------------------------------------------------------

def load_and_normalize_csv(path=None):
    """Legacy signature kept for backwards compatibility.
    ``path`` parameter is ignored; data always comes from the database.
    """
    return _query_to_dataframe()


def analyze_growth(file_path=None, user_email=None):
    """Return habit completion percentages for the given user (or all users).

    This mirrors :func:`logic.analyze_csv.analyze_growth` but operates on the
    dataframe produced by the database query rather than reading a CSV.
    """
    df = _query_to_dataframe(user_email)
    if df.empty:
        return {}

    if user_email:
        df = df[df['username'] == user_email.strip().lower()]
    if df.empty:
        return {}

    # reuse helpers from analyze_csv for normalization and scoring
    df = map_habit_values(df)
    df = calculate_daily_scores(df)

    habit_cols = ['physics', 'additional_subject_chemistrymaths',
                  'exercise', 'wake_up', 'screen_control']
    stats = {}
    for col in habit_cols:
        if col in df.columns:
            stats[col.replace('_', ' ').title()] = round(df[col].mean() * 100, 2)
    return stats


def generate_user_summaries(df=None):
    # ``df`` argument kept for compatibility; ignored
    all_df = _query_to_dataframe()
    if all_df.empty:
        return pd.DataFrame()
    # reuse the existing pdf-friendly implementation
    return _old_generate_user_summaries(all_df)


def generate_monthly_progress(file_path, output_path, user_email=None):
    # we ignore file_path and build df from the database
    df = _query_to_dataframe(user_email)
    if df.empty:
        return None

    df = map_habit_values(df)
    df = calculate_daily_scores(df)

    # group by month and compute mean daily_score
    df['month'] = df['timestamp'].dt.to_period('M')
    monthly = df.groupby('month')['daily_score'].mean().reset_index()
    if monthly.empty:
        return None

    months = monthly['month'].astype(str).tolist()
    scores = monthly['daily_score'].tolist()

    import matplotlib.pyplot as plt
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


def generate_analytics_data(df, user_email):
    # ``df`` argument ignored; we query directly
    real_df = _query_to_dataframe(user_email)
    return _old_generate_analytics_data(real_df, user_email)


# convenience helpers used by other parts of the app

def get_user_stats(email):
    """Return same dictionary that ``analyze_growth`` would produce for a user."""
    return analyze_growth(None, user_email=email)


def get_dataframe_for_user(email):
    return _query_to_dataframe(user_email=email)
