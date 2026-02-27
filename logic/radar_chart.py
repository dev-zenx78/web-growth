import os
import matplotlib.pyplot as plt
import numpy as np


def generate_radar(stats, output_path):
    categories = list(stats.keys())
    values = list(stats.values())
    if not categories:
        return None

    num_vars = len(categories)
    angles = np.linspace(0, 2 * np.pi, num_vars, endpoint=False).tolist()
    values += values[:1]
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(polar=True))
    ax.fill(angles, values, color='blue', alpha=0.25)
    ax.plot(angles, values, color='blue', linewidth=2)
    ax.set_yticklabels([])
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(categories)

    os.makedirs(os.path.dirname(output_path) or '.', exist_ok=True)
    plt.savefig(output_path)
    plt.close()
    return output_path


def plot_radar_chart(habit_averages, username):
    labels = ['Physics', 'Additional Subject', 'Exercise', 'Wake Up', 'Screen Control']
    values = habit_averages.values.tolist()
    values = values + values[:1]
    angles = np.linspace(0, 2 * np.pi, len(labels), endpoint=False).tolist()
    angles += angles[:1]

    fig, ax = plt.subplots(figsize=(6, 6), subplot_kw=dict(projection='polar'))
    ax.fill(angles, values, 'b', alpha=0.25)
    ax.plot(angles, values, 'o-', linewidth=2)
    ax.set_xticks(angles[:-1])
    ax.set_xticklabels(labels)
    ax.set_ylim(0, 1)
    ax.set_title(f'Habit Averages for {username}', size=16, fontweight='bold', pad=20)
    plt.tight_layout()

    os.makedirs('data/individual_images', exist_ok=True)
    filename = f'data/individual_images/{username}_radar.png'
    plt.savefig(filename)
    plt.close()
    return filename
