This file is a merged representation of the entire codebase, combined into a single document by Repomix.

# File Summary

## Purpose
This file contains a packed representation of the entire repository's contents.
It is designed to be easily consumable by AI systems for analysis, code review,
or other automated processes.

## File Format
The content is organized as follows:
1. This summary section
2. Repository information
3. Directory structure
4. Repository files (if enabled)
5. Multiple file entries, each consisting of:
  a. A header with the file path (## File: path/to/file)
  b. The full contents of the file in a code block

## Usage Guidelines
- This file should be treated as read-only. Any changes should be made to the
  original repository files, not this packed version.
- When processing this file, use the file path to distinguish
  between different files in the repository.
- Be aware that this file may contain sensitive information. Handle it with
  the same level of security as you would the original repository.

## Notes
- Some files may have been excluded based on .gitignore rules and Repomix's configuration
- Binary files are not included in this packed representation. Please refer to the Repository Structure section for a complete list of file paths, including binary files
- Files matching patterns in .gitignore are excluded
- Files matching default ignore patterns are excluded
- Files are sorted by Git change count (files with more changes are at the bottom)

# Directory Structure
```
analytics-pro.html
badges-pro.html
dashboard-pro.html
README.md
settings-pro.html
signup-pro.html
tasks-pro.html
vercel.json
vscode-profile-2026-02-18-16-40-36.cpuprofile
```

# Files

## File: analytics-pro.html
```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Analytics - Growth Tracker Pro</title>
    <meta name="description" content="Analyze your habit patterns and track your progress with detailed analytics">
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- Simple Authentication Check -->
    <script>
        if (!localStorage.getItem('googleUser')) {
            window.location.href = 'signup-pro.html';
        }
    </script>
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Chart.js -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    
    <style>
        /* Enhanced Dashboard Styles */
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            transition: var(--transition);
        }
        
        .dashboard-layout {
            display: flex;
            min-height: 100vh;
            background: var(--bg-primary);
        }
        
        /* Sidebar Styles */
        .sidebar {
            width: 280px;
            background: var(--card-bg);
            border-right: 1px solid var(--border);
            padding: 2rem 1.5rem;
            transition: var(--transition);
            backdrop-filter: blur(10px);
        }
        
        .sidebar-logo {
            display: flex;
            align-items: center;
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 3rem;
            text-decoration: none;
            transition: var(--transition);
        }
        
        .sidebar-logo:hover {
            transform: translateX(4px);
        }
        
        .sidebar-logo i {
            margin-right: 0.75rem;
            font-size: 1.75rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .sidebar-nav {
            list-style: none;
            padding: 0;
        }
        
        .sidebar-nav li {
            margin-bottom: 0.5rem;
        }
        
        .sidebar-nav a {
            display: flex;
            align-items: center;
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            text-decoration: none;
            border-radius: 12px;
            transition: var(--transition);
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }
        
        .sidebar-nav a::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: 3px;
            background: var(--accent);
            transform: translateX(-100%);
            transition: var(--transition);
        }
        
        .sidebar-nav a:hover,
        .sidebar-nav a.active {
            background: rgba(79, 70, 229, 0.1);
            color: var(--accent);
            transform: translateX(4px);
        }
        
        .sidebar-nav a.active::before {
            transform: translateX(0);
        }
        
        .sidebar-nav i {
            margin-right: 1rem;
            width: 20px;
            text-align: center;
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            padding: 2rem;
            overflow-y: auto;
            background: var(--bg-primary);
        }
        
        /* Analytics Header */
        .analytics-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding: 1.5rem;
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
        }
        
        .analytics-header h1 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--text-primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .analytics-header p {
            color: var(--text-secondary);
            font-size: 1.1rem;
        }
        
        .header-actions {
            display: flex;
            gap: 1rem;
            align-items: center;
        }
        
        .user-menu {
            display: flex;
            align-items: center;
            gap: 1rem;
            padding: 0.75rem 1.25rem;
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 12px;
            cursor: pointer;
            transition: var(--transition);
        }
        
        .user-menu:hover {
            border-color: var(--accent);
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }
        
        .user-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 700;
            font-size: 1.1rem;
        }
        
        /* Date Range Selector */
        .date-range-selector {
            display: flex;
            gap: 1rem;
            margin-bottom: 2rem;
            flex-wrap: wrap;
        }
        
        .date-range-btn {
            padding: 0.75rem 1.25rem;
            border: 1px solid var(--border);
            background: var(--card-bg);
            color: var(--text-secondary);
            border-radius: 12px;
            cursor: pointer;
            transition: var(--transition);
            font-weight: 500;
        }
        
        .date-range-btn:hover,
        .date-range-btn.active {
            background: var(--accent);
            color: white;
            border-color: var(--accent);
            transform: translateY(-2px);
            box-shadow: var(--shadow-md);
        }
        
        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(250px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }
        
        .stat-card {
            background: var(--card-bg);
            padding: 2rem;
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            transition: var(--transition);
            position: relative;
            overflow: hidden;
            text-align: center;
        }
        
        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: var(--shadow-lg);
        }
        
        .stat-value {
            font-size: 2.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 0.5rem;
        }
        
        .stat-label {
            color: var(--text-secondary);
            font-size: 1rem;
            font-weight: 500;
        }
        
        /* Analytics Grid */
        .analytics-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(400px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }
        
        .analytics-card {
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            overflow: hidden;
            transition: var(--transition);
        }
        
        .analytics-card:hover {
            box-shadow: var(--shadow-lg);
        }
        
        .analytics-card h3 {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 1rem;
            padding: 2rem 2rem 0 2rem;
        }
        
        .chart-container {
            position: relative;
            height: 300px;
            padding: 0 2rem 2rem 2rem;
        }
        
        /* Habit Performance */
        .habit-performance {
            padding: 2rem;
        }
        
        .habit-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem;
            background: var(--bg-secondary);
            border-radius: 12px;
            margin-bottom: 0.75rem;
            transition: var(--transition);
        }
        
        .habit-item:hover {
            background: var(--bg-tertiary);
            transform: translateX(4px);
        }
        
        .habit-name {
            font-weight: 600;
            color: var(--text-primary);
        }
        
        .habit-stats {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .completion-rate {
            font-weight: 700;
            color: var(--accent);
            font-size: 1.1rem;
        }
        
        .progress-bar {
            width: 120px;
            height: 8px;
            background: var(--bg-tertiary);
            border-radius: 4px;
            overflow: hidden;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
            border-radius: 4px;
            transition: width 0.5s ease;
        }
        
        /* Theme Selector */
        .theme-selector {
            position: fixed;
            top: 2rem;
            right: 2rem;
            z-index: 1000;
        }
        
        .theme-toggle {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            border: none;
            background: var(--card-bg);
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            color: var(--accent);
            border: 2px solid var(--border);
        }
        
        .theme-toggle:hover {
            transform: scale(1.1) rotate(180deg);
            box-shadow: var(--shadow-xl);
        }
        
        /* Responsive Design */
        @media (max-width: 1200px) {
            .analytics-grid {
                grid-template-columns: 1fr;
            }
        }
        
        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .analytics-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }
            
            .stats-grid {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .theme-selector {
                top: 1rem;
                right: 1rem;
            }
            
            .theme-toggle {
                width: 48px;
                height: 48px;
                font-size: 1.125rem;
            }
        }
        
        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }
    </style>
</head>
<body>
    <div class="dashboard-layout">
        <!-- Sidebar -->
        <aside class="sidebar">
            <a href="dashboard-pro.html" class="sidebar-logo">
                <i class="fas fa-chart-line"></i>
                Growth Tracker Pro
            </a>
            
            <nav>
                <ul class="sidebar-nav">
                    <li><a href="dashboard-pro.html"><i class="fas fa-home"></i> Dashboard</a></li>
                    <li><a href="tasks-pro.html"><i class="fas fa-tasks"></i> Tasks</a></li>
                    <li><a href="analytics-pro.html" class="active"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li><a href="badges-pro.html"><i class="fas fa-trophy"></i> Badges</a></li>
                    <li><a href="leaderboard-pro.html"><i class="fas fa-medal"></i> Leaderboard</a></li>
                    <li><a href="profile-pro.html"><i class="fas fa-user"></i> Profile</a></li>
                    <li><a href="settings-pro.html"><i class="fas fa-cog"></i> Settings</a></li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content -->
        <main class="main-content">
            <!-- Analytics Header -->
            <div class="analytics-header fade-in-up">
                <div>
                    <h1>Analytics Dashboard</h1>
                    <p>Track your progress and analyze your habit patterns</p>
                </div>
                
                <div class="header-actions">
                    <button class="btn btn-outline" onclick="logout()">
                        <i class="fas fa-sign-out-alt"></i>
                        Sign Out
                    </button>
                    <div class="user-menu">
                        <div class="user-avatar" id="userAvatar"></div>
                        <span id="userName"></span>
                        <i class="fas fa-chevron-down"></i>
                    </div>
                </div>
            </div>
            
            <!-- Date Range Selector -->
            <div class="date-range-selector fade-in-up">
                <button class="date-range-btn" data-range="7">Last 7 Days</button>
                <button class="date-range-btn active" data-range="30">Last 30 Days</button>
                <button class="date-range-btn" data-range="90">Last 90 Days</button>
                <button class="date-range-btn" data-range="365">Last Year</button>
                <button class="date-range-btn" data-range="all">All Time</button>
            </div>
            
            <!-- Stats Overview -->
            <div class="stats-grid">
                <div class="stat-card fade-in-up">
                    <div class="stat-value">87%</div>
                    <div class="stat-label">Overall Completion Rate</div>
                </div>
                <div class="stat-card fade-in-up">
                    <div class="stat-value">24</div>
                    <div class="stat-label">Current Streak (Days)</div>
                </div>
                <div class="stat-card fade-in-up">
                    <div class="stat-value">156</div>
                    <div class="stat-label">Total Habits Completed</div>
                </div>
                <div class="stat-card fade-in-up">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Active Habits</div>
                </div>
            </div>
            
            <!-- Analytics Grid -->
            <div class="analytics-grid">
                <!-- Progress Chart -->
                <div class="analytics-card fade-in-up">
                    <h3>Progress Over Time</h3>
                    <div class="chart-container">
                        <canvas id="progressChart"></canvas>
                    </div>
                </div>
                
                <!-- Habit Categories -->
                <div class="analytics-card fade-in-up">
                    <h3>Habit Categories</h3>
                    <div class="chart-container">
                        <canvas id="categoriesChart"></canvas>
                    </div>
                </div>
                
                <!-- Weekly Pattern -->
                <div class="analytics-card fade-in-up">
                    <h3>Weekly Pattern</h3>
                    <div class="chart-container">
                        <canvas id="weeklyChart"></canvas>
                    </div>
                </div>
                
                <!-- Habit Performance -->
                <div class="analytics-card fade-in-up">
                    <h3>Habit Performance</h3>
                    <div class="habit-performance">
                        <div class="habit-item">
                            <span class="habit-name">Morning Exercise</span>
                            <div class="habit-stats">
                                <span class="completion-rate">92%</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: 92%"></div>
                                </div>
                            </div>
                        </div>
                        <div class="habit-item">
                            <span class="habit-name">Read for 30 min</span>
                            <div class="habit-stats">
                                <span class="completion-rate">78%</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: 78%"></div>
                                </div>
                            </div>
                        </div>
                        <div class="habit-item">
                            <span class="habit-name">Meditation</span>
                            <div class="habit-stats">
                                <span class="completion-rate">85%</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: 85%"></div>
                                </div>
                            </div>
                        </div>
                        <div class="habit-item">
                            <span class="habit-name">Drink 8 glasses water</span>
                            <div class="habit-stats">
                                <span class="completion-rate">95%</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: 95%"></div>
                                </div>
                            </div>
                        </div>
                        <div class="habit-item">
                            <span class="habit-name">Code for 1 hour</span>
                            <div class="habit-stats">
                                <span class="completion-rate">67%</span>
                                <div class="progress-bar">
                                    <div class="progress-fill" style="width: 67%"></div>
                                </div>
                            </div>
                        </div>
                    </div>
                </div>
            </div>
        </main>
    </div>
    
    <!-- Theme Selector -->
    <div class="theme-selector">
        <button class="theme-toggle" onclick="toggleTheme()">
            <i class="fas fa-moon" id="themeIcon"></i>
        </button>
    </div>
    
    <!-- Include Footer -->
    <div id="footer-container"></div>

    <script>
        // Theme Management
        function initTheme() {
            const savedTheme = localStorage.getItem('theme') || 'light';
            document.documentElement.setAttribute('data-theme', savedTheme);
            updateThemeIcon(savedTheme);
        }
        
        function toggleTheme() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            updateThemeIcon(newTheme);
            
            // Update charts for theme change
            updateChartsTheme();
        }
        
        function updateThemeIcon(theme) {
            const icon = document.getElementById('themeIcon');
            if (icon) {
                icon.className = theme === 'light' ? 'fas fa-moon' : 'fas fa-sun';
            }
        }
        
        // Initialize theme
        initTheme();
        
        // Chart Management
        let charts = {};
        
        function getChartColors() {
            const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
            return {
                text: isDark ? '#ffffff' : '#1e293b',
                grid: isDark ? '#374151' : '#e5e7eb',
                accent: '#4f46e5',
                success: '#10b981',
                warning: '#f59e0b',
                danger: '#ef4444',
                purple: '#9333ea'
            };
        }
        
        function initializeCharts() {
            const colors = getChartColors();
            
            // Progress Chart
            const progressCtx = document.getElementById('progressChart');
            if (progressCtx) {
                charts.progressChart = new Chart(progressCtx, {
                    type: 'line',
                    data: {
                        labels: ['Week 1', 'Week 2', 'Week 3', 'Week 4'],
                        datasets: [{
                            label: 'Completion Rate',
                            data: [75, 82, 88, 87],
                            borderColor: colors.accent,
                            backgroundColor: `${colors.accent}20`,
                            tension: 0.4,
                            fill: true,
                            pointBackgroundColor: colors.accent,
                            pointBorderColor: '#fff',
                            pointBorderWidth: 2,
                            pointRadius: 6,
                            pointHoverRadius: 8
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                display: false
                            }
                        },
                        scales: {
                            x: {
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            },
                            y: {
                                beginAtZero: true,
                                max: 100,
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            }
                        }
                    }
                });
            }
            
            // Categories Chart
            const categoriesCtx = document.getElementById('categoriesChart');
            if (categoriesCtx) {
                charts.categoriesChart = new Chart(categoriesCtx, {
                    type: 'doughnut',
                    data: {
                        labels: ['Health', 'Learning', 'Productivity', 'Mindfulness'],
                        datasets: [{
                            data: [35, 25, 30, 10],
                            backgroundColor: [
                                colors.accent,
                                colors.success,
                                colors.warning,
                                colors.purple
                            ],
                            borderWidth: 0
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                position: 'bottom',
                                labels: {
                                    color: colors.text,
                                    padding: 20
                                }
                            }
                        }
                    }
                });
            }
            
            // Weekly Pattern Chart
            const weeklyCtx = document.getElementById('weeklyChart');
            if (weeklyCtx) {
                charts.weeklyChart = new Chart(weeklyCtx, {
                    type: 'bar',
                    data: {
                        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                        datasets: [{
                            label: 'Habits Completed',
                            data: [8, 7, 9, 6, 8, 5, 4],
                            backgroundColor: colors.accent,
                            borderRadius: 8
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                display: false
                            }
                        },
                        scales: {
                            x: {
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            },
                            y: {
                                beginAtZero: true,
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            }
                        }
                    }
                });
            }
        }
        
        function updateChartsTheme() {
            const colors = getChartColors();
            
            // Update all charts with new theme colors
            Object.values(charts).forEach(chart => {
                if (chart.options.scales) {
                    if (chart.options.scales.x) {
                        chart.options.scales.x.grid.color = colors.grid;
                        chart.options.scales.x.ticks.color = colors.text;
                    }
                    if (chart.options.scales.y) {
                        chart.options.scales.y.grid.color = colors.grid;
                        chart.options.scales.y.ticks.color = colors.text;
                    }
                }
                
                if (chart.options.plugins && chart.options.plugins.legend) {
                    chart.options.plugins.legend.labels.color = colors.text;
                }
                
                chart.update();
            });
        }
        
        // Date Range Selector
        document.querySelectorAll('.date-range-btn').forEach(btn => {
            btn.addEventListener('click', function() {
                document.querySelectorAll('.date-range-btn').forEach(b => b.classList.remove('active'));
                this.classList.add('active');
                
                // Here you would typically fetch new data based on the selected range
                const range = this.getAttribute('data-range');
                console.log('Selected range:', range);
            });
        });
        
        // User Management
        function updateUserInfo(user) {
            if (!user) return;
            
            // Update user avatar
            const userAvatar = document.getElementById('userAvatar');
            if (userAvatar) {
                if (user.picture) {
                    userAvatar.innerHTML = '<img src="' + user.picture + '" style="width: 100%; height: 100%; border-radius: 50%; object-fit: cover;">';
                } else {
                    userAvatar.textContent = user.name.split(' ').map(n => n[0]).join('').toUpperCase();
                }
            }
            
            // Update user name
            const userName = document.getElementById('userName');
            if (userName) {
                userName.textContent = user.name;
            }
        }
        
        function logout() {
            localStorage.removeItem('googleUser');
            window.location.href = 'signup-pro.html';
        }
        
        // Initialize Analytics
        document.addEventListener('DOMContentLoaded', function() {
            // Simulate user data
            const currentUser = {
                id: 'user123',
                name: 'John Doe',
                email: 'john@example.com',
                picture: null
            };
            
            updateUserInfo(currentUser);
            initializeCharts();
            
            // Add fade-in animation to elements
            const elements = document.querySelectorAll('.fade-in-up');
            elements.forEach((el, index) => {
                el.style.animationDelay = `${index * 0.1}s`;
            });
        });
        
        // Load Navigation Components
        async function loadNavigation() {
            try {
                const response = await fetch('components/navigation.html');
                const html = await response.text();
                
                const parts = html.split('<!-- Footer -->');
                const footerHtml = '<!-- Footer -->' + parts[1];
                
                const footerContainer = document.getElementById('footer-container');
                if (footerContainer) footerContainer.innerHTML = footerHtml;
                
            } catch (error) {
                console.error('Failed to load navigation:', error);
            }
        }
        
        // Load navigation when DOM is ready
        document.addEventListener('DOMContentLoaded', loadNavigation);
    </script>
</body>
</html>
```

## File: badges-pro.html
```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Badges - Growth Tracker Pro</title>
    <meta name="description" content="View your achievements and badges earned on your growth journey">
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- Simple Authentication Check -->
    <script>
        if (!localStorage.getItem('googleUser')) {
            window.location.href = 'signup-pro.html';
        }
    </script>
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <!-- User Data Manager -->
    <script src="js/user-data-manager.js"></script>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        /* Enhanced Dashboard Styles */
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            transition: var(--transition);
        }
        
        .dashboard-layout {
            display: flex;
            min-height: 100vh;
            background: var(--bg-primary);
        }
        
        /* Sidebar Styles */
        .sidebar {
            width: 280px;
            background: var(--card-bg);
            border-right: 1px solid var(--border);
            padding: 2rem 1.5rem;
            transition: var(--transition);
            backdrop-filter: blur(10px);
        }
        
        .sidebar-logo {
            display: flex;
            align-items: center;
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 3rem;
            text-decoration: none;
            transition: var(--transition);
        }
        
        .sidebar-logo:hover {
            transform: translateX(4px);
        }
        
        .sidebar-logo i {
            margin-right: 0.75rem;
            font-size: 1.75rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .sidebar-nav {
            list-style: none;
            padding: 0;
        }
        
        .sidebar-nav li {
            margin-bottom: 0.5rem;
        }
        
        .sidebar-nav a {
            display: flex;
            align-items: center;
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            text-decoration: none;
            border-radius: 12px;
            transition: var(--transition);
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }
        
        .sidebar-nav a::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: 3px;
            background: var(--accent);
            transform: translateX(-100%);
            transition: var(--transition);
        }
        
        .sidebar-nav a:hover,
        .sidebar-nav a.active {
            background: rgba(79, 70, 229, 0.1);
            color: var(--accent);
            transform: translateX(4px);
        }
        
        .sidebar-nav a.active::before {
            transform: translateX(0);
        }
        
        .sidebar-nav i {
            margin-right: 1rem;
            width: 20px;
            text-align: center;
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            padding: 2rem;
            overflow-y: auto;
            background: var(--bg-primary);
        }
        
        /* Badges Header */
        .badges-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding: 1.5rem;
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
        }
        
        .badges-header h1 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--text-primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .badges-header p {
            color: var(--text-secondary);
            font-size: 1.1rem;
        }
        
        .header-actions {
            display: flex;
            gap: 1rem;
            align-items: center;
        }
        
        .user-menu {
            display: flex;
            align-items: center;
            gap: 1rem;
            padding: 0.75rem 1.25rem;
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 12px;
            cursor: pointer;
            transition: var(--transition);
        }
        
        .user-menu:hover {
            border-color: var(--accent);
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }
        
        .user-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 700;
            font-size: 1.1rem;
        }
        
        /* Stats Overview */
        .stats-overview {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }
        
        .stat-card {
            background: var(--card-bg);
            padding: 2rem;
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            transition: var(--transition);
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        
        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: var(--shadow-lg);
        }
        
        .stat-value {
            font-size: 2.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 0.5rem;
        }
        
        .stat-label {
            color: var(--text-secondary);
            font-size: 1rem;
            font-weight: 500;
        }
        
        /* Badges Grid */
        .badges-grid {
            display: grid;
            grid-template-columns: repeat(auto-fill, minmax(280px, 1fr));
            gap: 2rem;
            margin-bottom: 2rem;
        }
        
        .badge-card {
            background: var(--card-bg);
            border-radius: 16px;
            padding: 2rem;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            transition: var(--transition);
            text-align: center;
            position: relative;
            overflow: hidden;
        }
        
        .badge-card:hover {
            transform: translateY(-8px) scale(1.02);
            box-shadow: var(--shadow-xl);
        }
        
        .badge-card.earned {
            background: linear-gradient(135deg, var(--card-bg), rgba(79, 70, 229, 0.05));
            border-color: var(--accent);
        }
        
        .badge-card.locked {
            opacity: 0.6;
            filter: grayscale(0.8);
        }
        
        .badge-icon {
            width: 80px;
            height: 80px;
            margin: 0 auto 1.5rem;
            border-radius: 50%;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 2rem;
            position: relative;
        }
        
        .badge-card.earned .badge-icon {
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            color: white;
            box-shadow: 0 8px 32px rgba(79, 70, 229, 0.3);
        }
        
        .badge-card.locked .badge-icon {
            background: var(--bg-tertiary);
            color: var(--text-secondary);
        }
        
        .badge-name {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
        }
        
        .badge-description {
            color: var(--text-secondary);
            font-size: 0.9rem;
            margin-bottom: 1rem;
            line-height: 1.5;
        }
        
        .badge-progress {
            margin-top: 1rem;
        }
        
        .progress-bar {
            width: 100%;
            height: 8px;
            background: var(--bg-tertiary);
            border-radius: 4px;
            overflow: hidden;
            margin-bottom: 0.5rem;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
            border-radius: 4px;
            transition: width 0.5s ease;
        }
        
        .progress-text {
            font-size: 0.875rem;
            color: var(--text-secondary);
            font-weight: 500;
        }
        
        /* Theme Selector */
        .theme-selector {
            position: fixed;
            top: 2rem;
            right: 2rem;
            z-index: 1000;
        }
        
        .theme-toggle {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            border: none;
            background: var(--card-bg);
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            color: var(--accent);
            border: 2px solid var(--border);
        }
        
        .theme-toggle:hover {
            transform: scale(1.1) rotate(180deg);
            box-shadow: var(--shadow-xl);
        }
        
        /* Responsive Design */
        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .badges-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }
            
            .stats-overview {
                grid-template-columns: repeat(2, 1fr);
            }
            
            .badges-grid {
                grid-template-columns: 1fr;
            }
            
            .theme-selector {
                top: 1rem;
                right: 1rem;
            }
            
            .theme-toggle {
                width: 48px;
                height: 48px;
                font-size: 1.125rem;
            }
        }
        
        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }
    </style>
</head>
<body>
    <div class="dashboard-layout">
        <!-- Sidebar -->
        <aside class="sidebar">
            <a href="dashboard-pro.html" class="sidebar-logo">
                <i class="fas fa-chart-line"></i>
                Growth Tracker Pro
            </a>
            
            <nav>
                <ul class="sidebar-nav">
                    <li><a href="dashboard-pro.html"><i class="fas fa-home"></i> Dashboard</a></li>
                    <li><a href="tasks-pro.html"><i class="fas fa-tasks"></i> Tasks</a></li>
                    <li><a href="analytics-pro.html"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li><a href="badges-pro.html" class="active"><i class="fas fa-trophy"></i> Badges</a></li>
                    <li><a href="leaderboard-pro.html"><i class="fas fa-medal"></i> Leaderboard</a></li>
                    <li><a href="profile-pro.html"><i class="fas fa-user"></i> Profile</a></li>
                    <li><a href="settings-pro.html"><i class="fas fa-cog"></i> Settings</a></li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content -->
        <main class="main-content">
            <!-- Badges Header -->
            <div class="badges-header">
                <div>
                    <h1>Achievements & Badges</h1>
                    <p>Track your progress and celebrate your accomplishments</p>
                </div>
                <div class="header-actions">
                    <div class="user-menu">
                        <div class="user-avatar" id="userAvatar"></div>
                        <span id="userName"></span>
                    </div>
                </div>
            </div>
            
            <!-- Stats Overview -->
            <div class="stats-overview">
                <div class="stat-card">
                    <div class="stat-value">12</div>
                    <div class="stat-label">Gold Badges</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">8</div>
                    <div class="stat-label">Silver Badges</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">15</div>
                    <div class="stat-label">Bronze Badges</div>
                </div>
                
                <div class="stat-card">
                    <div class="stat-value">35</div>
                    <div class="stat-label">Total Points</div>
                </div>
            </div>
            
            <!-- Badges Grid -->
            <div class="badges-grid">
                <!-- Week Warrior Badge -->
                <div class="badge-card earned">
                    <div class="badge-icon">
                        <i class="fas fa-fire"></i>
                    </div>
                    <div class="badge-name">Week Warrior</div>
                    <div class="badge-description">Complete all habits for 7 consecutive days</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 100%;"></div>
                        </div>
                        <div class="progress-text">Completed! 🎉</div>
                    </div>
                </div>
                
                <!-- Habit Master Badge -->
                <div class="badge-card earned">
                    <div class="badge-icon">
                        <i class="fas fa-crown"></i>
                    </div>
                    <div class="badge-name">Habit Master</div>
                    <div class="badge-description">Maintain 90% completion rate for 30 days</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 100%;"></div>
                        </div>
                        <div class="progress-text">Completed! 🎉</div>
                    </div>
                </div>
                
                <!-- Early Bird Badge -->
                <div class="badge-card earned">
                    <div class="badge-icon">
                        <i class="fas fa-sun"></i>
                    </div>
                    <div class="badge-name">Early Bird</div>
                    <div class="badge-description">Complete morning habits before 8 AM for 14 days</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 100%;"></div>
                        </div>
                        <div class="progress-text">Completed! 🎉</div>
                    </div>
                </div>
                
                <!-- Month Warrior Badge -->
                <div class="badge-card locked">
                    <div class="badge-icon">
                        <i class="fas fa-calendar-check"></i>
                    </div>
                    <div class="badge-name">Month Warrior</div>
                    <div class="badge-description">Complete all habits for 30 consecutive days</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 73%;"></div>
                        </div>
                        <div class="progress-text">22/30 days completed</div>
                    </div>
                </div>
                
                <!-- Century Club Badge -->
                <div class="badge-card locked">
                    <div class="badge-icon">
                        <i class="fas fa-bullseye"></i>
                    </div>
                    <div class="badge-name">Century Club</div>
                    <div class="badge-description">Track habits for 100 consecutive days</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 45%;"></div>
                        </div>
                        <div class="progress-text">45/100 days completed</div>
                    </div>
                </div>
                
                <!-- Speed Demon Badge -->
                <div class="badge-card earned">
                    <div class="badge-icon">
                        <i class="fas fa-bolt"></i>
                    </div>
                    <div class="badge-name">Speed Demon</div>
                    <div class="badge-description">Complete all daily habits within 2 hours</div>
                    <div class="badge-progress">
                        <div class="progress-bar">
                            <div class="progress-fill" style="width: 100%;"></div>
                        </div>
                        <div class="progress-text">Completed! 🎉</div>
                    </div>
                </div>
            </div>
        </main>
    </div>

    <div id="footer-container"></div>

    <script>
        // Load Badge Data with Real User Data
        function loadBadgeData() {
            const badgesData = window.userDataManager.getBadgesData();
            
            // Update stats overview
            updateStatsOverview(badgesData);
            
            // Update badge progress
            updateBadgeProgress(badgesData);
        }
        
        // Update Stats Overview
        function updateStatsOverview(badgesData) {
            const statValues = document.querySelectorAll('.stat-value');
            if (statValues.length >= 4) {
                statValues[0].textContent = badgesData.badges.filter(b => b.type === 'gold').length;
                statValues[1].textContent = badgesData.badges.filter(b => b.type === 'silver').length;
                statValues[2].textContent = badgesData.badges.filter(b => b.type === 'bronze' || b.type === 'platinum').length;
                statValues[3].textContent = badgesData.totalDays;
            }
        }
        
        // Update Badge Progress
        function updateBadgeProgress(badgesData) {
            // Update Month Warrior progress
            const monthWarriorBadge = document.querySelector('.badge-card.locked');
            if (monthWarriorBadge && badgesData.currentStreak < 30) {
                const progressFill = monthWarriorBadge.querySelector('.progress-fill');
                const progressText = monthWarriorBadge.querySelector('.progress-text');
                progressFill.style.width = (badgesData.currentStreak / 30 * 100) + '%';
                progressText.textContent = `${badgesData.currentStreak}/30 days completed`;
            }
            
            // Update Century Club progress
            const centuryClubBadge = document.querySelectorAll('.badge-card.locked')[1];
            if (centuryClubBadge && badgesData.totalDays < 100) {
                const progressFill = centuryClubBadge.querySelector('.progress-fill');
                const progressText = centuryClubBadge.querySelector('.progress-text');
                progressFill.style.width = (badgesData.totalDays / 100 * 100) + '%';
                progressText.textContent = `${badgesData.totalDays}/100 days completed`;
            }
        }
        
        // Update User Info for Badges Page
        function updateUserInfo(user) {
            if (!user) return;
            
            // Update user name
            const userNameElements = document.querySelectorAll('#userName, .user-name');
            userNameElements.forEach(element => {
                if (element) element.textContent = user.name;
            });

            // Update user avatar
            const userAvatarElements = document.querySelectorAll('#userAvatar, .user-avatar');
            userAvatarElements.forEach(element => {
                if (element) {
                    if (user.picture) {
                        element.style.backgroundImage = `url(${user.picture})`;
                        element.style.backgroundSize = 'cover';
                        element.style.backgroundPosition = 'center';
                        element.textContent = '';
                    } else {
                        const initials = user.name
                            .split(' ')
                            .map(n => n[0])
                            .join('')
                            .toUpperCase()
                            .slice(0, 2);
                        element.textContent = initials;
                    }
                }
            });
            
            // Update user email
            const userEmailElements = document.querySelectorAll('#userEmail, .user-email');
            userEmailElements.forEach(element => {
                if (element) element.textContent = user.email;
            });
        }
        
        // Check user authentication and load data
        window.addEventListener('load', () => {
            // Get real user data directly from localStorage
            const userStr = localStorage.getItem('googleUser');
            if (!userStr) {
                window.location.href = 'signup-pro.html';
            } else {
                const user = JSON.parse(userStr);
                console.log('Loading real user in badges:', user);
                
                // Update user display with real data
                updateUserInfo(user);
                
                // Load badge data
                loadBadgeData();
            }
        });
    </script>
    <script src="js/theme-switcher.js"></script>
    <script src="js/navigation.js"></script>
    <script src="js/auth-guard.js"></script>
</body>
</html>
```

## File: dashboard-pro.html
```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Dashboard - Growth Tracker Pro</title>
    <meta name="description" content="Track your habits and monitor your progress with Growth Tracker Pro">
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- Simple Authentication Check -->
    <script>
        // Check if user is authenticated, if not redirect to signup
        if (!localStorage.getItem('googleUser')) {
            window.location.href = 'signup-pro.html';
        }
    </script>
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <!-- User Data Manager -->
    <script src="js/user-data-manager.js"></script>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- JavaScript -->
    <script src="https://cdn.jsdelivr.net/npm/chart.js"></script>
    <script src="js/file-database.js"></script>
    <script src="js/file-data-manager.js"></script>
    <script src="js/file-analytics.js"></script>
    <script src="js/theme-switcher.js"></script>
    <script src="js/navigation.js"></script>
    
    <style>
        /* Enhanced Dashboard Styles */
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            transition: var(--transition);
        }
        
        .dashboard-layout {
            display: flex;
            min-height: 100vh;
            background: var(--bg-primary);
        }
        
        /* Sidebar Styles */
        .sidebar {
            width: 280px;
            background: var(--card-bg);
            border-right: 1px solid var(--border);
            padding: 2rem 1.5rem;
            transition: var(--transition);
            backdrop-filter: blur(10px);
        }
        
        .sidebar-logo {
            display: flex;
            align-items: center;
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 3rem;
            text-decoration: none;
            transition: var(--transition);
        }
        
        .sidebar-logo:hover {
            transform: translateX(4px);
        }
        
        .sidebar-logo i {
            margin-right: 0.75rem;
            font-size: 1.75rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .sidebar-nav {
            list-style: none;
            padding: 0;
        }
        
        .sidebar-nav li {
            margin-bottom: 0.5rem;
        }
        
        .sidebar-nav a {
            display: flex;
            align-items: center;
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            text-decoration: none;
            border-radius: 12px;
            transition: var(--transition);
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }
        
        .sidebar-nav a::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: 3px;
            background: var(--accent);
            transform: translateX(-100%);
            transition: var(--transition);
        }
        
        .sidebar-nav a:hover,
        .sidebar-nav a.active {
            background: rgba(79, 70, 229, 0.1);
            color: var(--accent);
            transform: translateX(4px);
        }
        
        .sidebar-nav a.active::before {
            transform: translateX(0);
        }
        
        .sidebar-nav i {
            margin-right: 1rem;
            width: 20px;
            text-align: center;
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            padding: 2rem;
            overflow-y: auto;
            background: var(--bg-primary);
        }
        
        /* Dashboard Header */
        .dashboard-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding: 1.5rem;
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
        }
        
        .welcome-message h1 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--text-primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .welcome-message p {
            color: var(--text-secondary);
            font-size: 1.1rem;
        }
        
        .header-actions {
            display: flex;
            gap: 1rem;
            align-items: center;
        }
        
        .user-menu {
            display: flex;
            align-items: center;
            gap: 1rem;
            padding: 0.75rem 1.25rem;
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 12px;
            cursor: pointer;
            transition: var(--transition);
        }
        
        .user-menu:hover {
            border-color: var(--accent);
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }
        
        .user-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 700;
            font-size: 1.1rem;
        }
        
        /* Stats Grid */
        .stats-grid {
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(280px, 1fr));
            gap: 1.5rem;
            margin-bottom: 2.5rem;
        }
        
        .stat-card {
            background: var(--card-bg);
            padding: 2rem;
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            transition: var(--transition);
            position: relative;
            overflow: hidden;
        }
        
        .stat-card::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            height: 4px;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
        }
        
        .stat-card:hover {
            transform: translateY(-4px);
            box-shadow: var(--shadow-lg);
        }
        
        .stat-card-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 1.5rem;
        }
        
        .stat-card-icon {
            width: 56px;
            height: 56px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.5rem;
            transition: var(--transition);
        }
        
        .stat-card-icon.blue {
            background: linear-gradient(135deg, #3b82f6, #1d4ed8);
            color: white;
        }
        
        .stat-card-icon.green {
            background: linear-gradient(135deg, #10b981, #059669);
            color: white;
        }
        
        .stat-card-icon.purple {
            background: linear-gradient(135deg, #9333ea, #7c3aed);
            color: white;
        }
        
        .stat-card-icon.orange {
            background: linear-gradient(135deg, #f59e0b, #d97706);
            color: white;
        }
        
        .stat-card-icon:hover {
            transform: scale(1.1) rotate(5deg);
        }
        
        .stat-card-value {
            font-size: 2.5rem;
            font-weight: 800;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            line-height: 1;
        }
        
        .stat-card-label {
            color: var(--text-secondary);
            font-size: 1rem;
            font-weight: 500;
        }
        
        .stat-card-change {
            font-size: 0.875rem;
            font-weight: 600;
            padding: 0.375rem 0.75rem;
            border-radius: 8px;
            display: inline-flex;
            align-items: center;
            gap: 0.25rem;
        }
        
        .stat-card-change.positive {
            background: rgba(16, 185, 129, 0.1);
            color: #059669;
        }
        
        .stat-card-change.negative {
            background: rgba(239, 68, 68, 0.1);
            color: #dc2626;
        }
        
        /* Dashboard Grid */
        .dashboard-grid {
            display: grid;
            grid-template-columns: 2fr 1fr;
            gap: 2rem;
            margin-bottom: 2.5rem;
        }
        
        .chart-card {
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            overflow: hidden;
            transition: var(--transition);
        }
        
        .chart-card:hover {
            box-shadow: var(--shadow-lg);
        }
        
        .chart-card-header {
            padding: 2rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: var(--bg-secondary);
        }
        
        .chart-card-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        
        .chart-card-body {
            padding: 2rem;
            position: relative;
        }
        
        /* Habits List */
        .habits-list {
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            overflow: hidden;
            transition: var(--transition);
        }
        
        .habits-list:hover {
            box-shadow: var(--shadow-lg);
        }
        
        .habits-list-header {
            padding: 2rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: var(--bg-secondary);
        }
        
        .habits-list-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        
        .habit-stats {
            display: flex;
            align-items: center;
            gap: 1rem;
        }
        
        .habit-progress-text {
            color: var(--text-secondary);
            font-weight: 500;
        }
        
        .habit-item {
            padding: 1.5rem 2rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            align-items: center;
            justify-content: space-between;
            transition: var(--transition);
        }
        
        .habit-item:hover {
            background: var(--bg-secondary);
        }
        
        .habit-item:last-child {
            border-bottom: none;
        }
        
        .habit-info {
            display: flex;
            align-items: center;
            gap: 1.25rem;
        }
        
        .habit-icon {
            width: 48px;
            height: 48px;
            border-radius: 12px;
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            transition: var(--transition);
        }
        
        .habit-icon:hover {
            transform: scale(1.1);
        }
        
        .habit-icon.red {
            background: linear-gradient(135deg, #ef4444, #dc2626);
            color: white;
        }
        
        .habit-icon.green {
            background: linear-gradient(135deg, #10b981, #059669);
            color: white;
        }
        
        .habit-icon.purple {
            background: linear-gradient(135deg, #9333ea, #7c3aed);
            color: white;
        }
        
        .habit-icon.orange {
            background: linear-gradient(135deg, #f59e0b, #d97706);
            color: white;
        }
        
        .habit-details h4 {
            font-size: 1rem;
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 0.25rem;
        }
        
        .habit-details p {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }
        
        .habit-checkbox {
            width: 24px;
            height: 24px;
            border: 2px solid var(--border);
            border-radius: 6px;
            cursor: pointer;
            transition: var(--transition);
            position: relative;
        }
        
        .habit-checkbox:hover {
            border-color: var(--accent);
            transform: scale(1.1);
        }
        
        .habit-checkbox.checked {
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            border-color: var(--accent);
        }
        
        .habit-checkbox.checked::after {
            content: '✓';
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: white;
            font-size: 0.875rem;
            font-weight: 700;
        }
        
        /* Progress Bar */
        .progress-bar {
            width: 100%;
            height: 8px;
            background: var(--bg-tertiary);
            border-radius: 4px;
            overflow: hidden;
            margin-top: 0.5rem;
        }
        
        .progress-fill {
            height: 100%;
            background: linear-gradient(90deg, var(--accent), var(--accent-hover));
            border-radius: 4px;
            transition: width 0.5s ease;
        }
        
        /* Theme Selector */
        .theme-selector {
            position: fixed;
            top: 2rem;
            right: 2rem;
            z-index: 1000;
        }
        
        .theme-toggle {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            border: none;
            background: var(--card-bg);
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            color: var(--accent);
            border: 2px solid var(--border);
        }
        
        .theme-toggle:hover {
            transform: scale(1.1) rotate(180deg);
            box-shadow: var(--shadow-xl);
        }
        
        /* Responsive Design */
        @media (max-width: 1200px) {
            .dashboard-grid {
                grid-template-columns: 1fr;
            }
        }
        
        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .dashboard-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }
            
            .stats-grid {
                grid-template-columns: 1fr;
            }
            
            .theme-selector {
                top: 1rem;
                right: 1rem;
            }
            
            .theme-toggle {
                width: 48px;
                height: 48px;
                font-size: 1.125rem;
            }
        }
        
        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }
        
        /* Loading Spinner */
        .loading-spinner {
            width: 40px;
            height: 40px;
            border: 3px solid var(--border);
            border-top: 3px solid var(--accent);
            border-radius: 50%;
            animation: spin 1s linear infinite;
            margin: 2rem auto;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
    </style>
</head>
<body>
    <div class="dashboard-layout">
        <!-- Sidebar -->
        <aside class="sidebar">
            <a href="dashboard-pro.html" class="sidebar-logo">
                <i class="fas fa-chart-line"></i>
                Growth Tracker Pro
            </a>
            
            <nav>
                <ul class="sidebar-nav">
                    <li><a href="dashboard-pro.html" class="active"><i class="fas fa-home"></i> Dashboard</a></li>
                    <li><a href="tasks-pro.html"><i class="fas fa-tasks"></i> Tasks</a></li>
                    <li><a href="analytics-pro.html"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li><a href="badges-pro.html"><i class="fas fa-trophy"></i> Badges</a></li>
                    <li><a href="leaderboard-pro.html"><i class="fas fa-medal"></i> Leaderboard</a></li>
                    <li><a href="profile-pro.html"><i class="fas fa-user"></i> Profile</a></li>
                    <li><a href="settings-pro.html"><i class="fas fa-cog"></i> Settings</a></li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content -->
        <main class="main-content">
            <!-- Dashboard Header -->
            <div class="dashboard-header fade-in-up">
                <div class="welcome-message">
                    <h1 id="welcomeMessage">Welcome back! 👋</h1>
                    <p>Here's what's happening with your habits today.</p>
                </div>
                
                <div class="header-actions">
                    <button class="btn btn-outline" onclick="logout()">
                        <i class="fas fa-sign-out-alt"></i>
                        Sign Out
                    </button>
                    <button class="btn btn-outline">
                        <i class="fas fa-bell"></i>
                    </button>
                    <div class="user-menu">
                        <div class="user-avatar" id="userAvatar"></div>
                        <span id="userName"></span>
                        <i class="fas fa-chevron-down"></i>
                    </div>
                </div>
            </div>
            
            <!-- Stats Grid -->
            <div class="stats-grid">
                <div class="stat-card fade-in-up">
                    <div class="stat-card-header">
                        <div class="stat-card-icon blue">
                            <i class="fas fa-fire"></i>
                        </div>
                        <span class="stat-card-change positive" style="display: none;">
                            <i class="fas fa-arrow-up"></i> +12%
                        </span>
                    </div>
                    <div class="stat-card-value" id="currentStreak">0</div>
                    <div class="stat-card-label">Current Streak</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: 75%"></div>
                    </div>
                </div>
                
                <div class="stat-card fade-in-up">
                    <div class="stat-card-header">
                        <div class="stat-card-icon green">
                            <i class="fas fa-check-circle"></i>
                        </div>
                        <span class="stat-card-change positive" style="display: none;">
                            <i class="fas fa-arrow-up"></i> +8%
                        </span>
                    </div>
                    <div class="stat-card-value" id="completionRate">0%</div>
                    <div class="stat-card-label">Completion Rate</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: 89%"></div>
                    </div>
                </div>
                
                <div class="stat-card fade-in-up">
                    <div class="stat-card-header">
                        <div class="stat-card-icon purple">
                            <i class="fas fa-calendar-check"></i>
                        </div>
                        <span class="stat-card-change positive" style="display: none;">
                            <i class="fas fa-arrow-up"></i> +5%
                        </span>
                    </div>
                    <div class="stat-card-value" id="totalDays">0</div>
                    <div class="stat-card-label">Total Days</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: 65%"></div>
                    </div>
                </div>
                
                <div class="stat-card fade-in-up">
                    <div class="stat-card-header">
                        <div class="stat-card-icon orange">
                            <i class="fas fa-trophy"></i>
                        </div>
                        <span class="stat-card-change positive" style="display: none;">
                            <i class="fas fa-arrow-up"></i> +2
                        </span>
                    </div>
                    <div class="stat-card-value" id="achievements">0</div>
                    <div class="stat-card-label">Achievements</div>
                    <div class="progress-bar">
                        <div class="progress-fill" style="width: 80%"></div>
                    </div>
                </div>
            </div>
            
            <!-- Dashboard Grid -->
            <div class="dashboard-grid">
                <!-- Weekly Progress Chart -->
                <div class="chart-card fade-in-up">
                    <div class="chart-card-header">
                        <h3 class="chart-card-title">Weekly Progress</h3>
                        <select class="form-select" style="width: auto; padding: 0.5rem 1rem;">
                            <option>This Week</option>
                            <option>Last Week</option>
                            <option>Last Month</option>
                        </select>
                    </div>
                    <div class="chart-card-body">
                        <canvas id="weeklyChart" height="300"></canvas>
                    </div>
                </div>
                
                <!-- Habit Categories -->
                <div class="chart-card fade-in-up">
                    <div class="chart-card-header">
                        <h3 class="chart-card-title">Habit Categories</h3>
                    </div>
                    <div class="chart-card-body">
                        <canvas id="categoryChart" height="300"></canvas>
                    </div>
                </div>
            </div>
            
            <!-- Today's Habits -->
            <div class="habits-list fade-in-up">
                <div class="habits-list-header">
                    <h3 class="habits-list-title">Today's Habits</h3>
                    <div class="habit-stats">
                        <span class="habit-progress-text" id="habitProgress">0/5 completed</span>
                    </div>
                </div>
                
                <div id="habitsContainer">
                    <!-- Habits will be loaded from database -->
                </div>
            </div>
        </main>
    </div>
    
    <!-- Theme Selector -->
    <div class="theme-selector">
        <button class="theme-toggle" onclick="toggleTheme()">
            <i class="fas fa-moon" id="themeIcon"></i>
        </button>
    </div>
    
    <!-- Include Footer -->
    <div id="footer-container"></div>

    <script>
        // Theme Management
        function initTheme() {
            const savedTheme = localStorage.getItem('theme') || 'light';
            document.documentElement.setAttribute('data-theme', savedTheme);
            updateThemeIcon(savedTheme);
        }
        
        function toggleTheme() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            updateThemeIcon(newTheme);
            
            // Update charts for theme change
            updateChartsTheme();
        }
        
        function updateThemeIcon(theme) {
            const icon = document.getElementById('themeIcon');
            if (icon) {
                icon.className = theme === 'light' ? 'fas fa-moon' : 'fas fa-sun';
            }
        }
        
        // Initialize theme
        initTheme();
        
        // Chart Management
        let charts = {};
        
        function getChartColors() {
            const isDark = document.documentElement.getAttribute('data-theme') === 'dark';
            return {
                text: isDark ? '#ffffff' : '#1e293b',
                grid: isDark ? '#374151' : '#e5e7eb',
                accent: '#4f46e5',
                success: '#10b981',
                warning: '#f59e0b',
                danger: '#ef4444',
                purple: '#9333ea'
            };
        }
        
        function initializeCharts() {
            const colors = getChartColors();
            
            // Weekly Progress Chart
            const weeklyCtx = document.getElementById('weeklyChart');
            if (weeklyCtx) {
                charts.weeklyChart = new Chart(weeklyCtx, {
                    type: 'line',
                    data: {
                        labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
                        datasets: [{
                            label: 'Habits Completed',
                            data: [4, 5, 3, 5, 4, 2, 3],
                            borderColor: colors.accent,
                            backgroundColor: `${colors.accent}20`,
                            tension: 0.4,
                            fill: true,
                            pointBackgroundColor: colors.accent,
                            pointBorderColor: '#fff',
                            pointBorderWidth: 2,
                            pointRadius: 6,
                            pointHoverRadius: 8
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                display: false
                            }
                        },
                        scales: {
                            x: {
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            },
                            y: {
                                beginAtZero: true,
                                grid: {
                                    color: colors.grid,
                                    drawBorder: false
                                },
                                ticks: {
                                    color: colors.text
                                }
                            }
                        }
                    }
                });
            }
            
            // Habit Categories Chart
            const categoryCtx = document.getElementById('categoryChart');
            if (categoryCtx) {
                charts.categoryChart = new Chart(categoryCtx, {
                    type: 'doughnut',
                    data: {
                        labels: ['Study', 'Exercise', 'Wake Up', 'Screen Time'],
                        datasets: [{
                            data: [35, 25, 20, 20],
                            backgroundColor: [
                                colors.accent,
                                colors.success,
                                colors.warning,
                                colors.purple
                            ],
                            borderWidth: 0
                        }]
                    },
                    options: {
                        responsive: true,
                        maintainAspectRatio: false,
                        plugins: {
                            legend: {
                                position: 'bottom',
                                labels: {
                                    color: colors.text,
                                    padding: 20
                                }
                            }
                        }
                    }
                });
            }
        }
        
        function updateChartsTheme() {
            const colors = getChartColors();
            
            // Update weekly chart
            if (charts.weeklyChart) {
                charts.weeklyChart.data.datasets[0].borderColor = colors.accent;
                charts.weeklyChart.data.datasets[0].backgroundColor = `${colors.accent}20`;
                charts.weeklyChart.options.scales.x.grid.color = colors.grid;
                charts.weeklyChart.options.scales.x.ticks.color = colors.text;
                charts.weeklyChart.options.scales.y.grid.color = colors.grid;
                charts.weeklyChart.options.scales.y.ticks.color = colors.text;
                charts.weeklyChart.update();
            }
            
            // Update category chart
            if (charts.categoryChart) {
                charts.categoryChart.data.datasets[0].backgroundColor = [
                    colors.accent,
                    colors.success,
                    colors.warning,
                    colors.purple
                ];
                charts.categoryChart.options.plugins.legend.labels.color = colors.text;
                charts.categoryChart.update();
            }
        }
        
        // Habits Management
        const habits = [
            {
                id: 'physics',
                name: 'Physics',
                description: '45 minutes minimum study',
                icon: 'fas fa-atom',
                color: 'red'
            },
            {
                id: 'additional_subject_chemistrymaths',
                name: 'Additional Subject',
                description: 'Chemistry or Maths 45 minutes',
                icon: 'fas fa-flask',
                color: 'green'
            },
            {
                id: 'exercise',
                name: 'Exercise',
                description: '50 pushups + 50 situps OR 2km run',
                icon: 'fas fa-running',
                color: 'purple'
            },
            {
                id: 'wake_up',
                name: 'Wake Up',
                description: 'Before 6:00 AM',
                icon: 'fas fa-clock',
                color: 'orange'
            },
            {
                id: 'screen_control',
                name: 'Screen Control',
                description: 'Less than 1 hour wasteful time',
                icon: 'fas fa-mobile-alt',
                color: 'red'
            }
        ];
        
        function loadTodayHabits() {
            const container = document.getElementById('habitsContainer');
            container.innerHTML = '';
            
            habits.forEach((habit, index) => {
                const habitElement = createHabitElement(habit, index === 0 || index === 2); // Simulate some completed
                container.appendChild(habitElement);
            });
            
            updateHabitProgress();
        }
        
        function createHabitElement(habit, isCompleted = false) {
            const div = document.createElement('div');
            div.className = 'habit-item';
            
            div.innerHTML = 
                '<div class="habit-info">' +
                    '<div class="habit-icon ' + habit.color + '">' +
                        '<i class="' + habit.icon + '"></i>' +
                    '</div>' +
                    '<div class="habit-details">' +
                        '<h4>' + habit.name + '</h4>' +
                        '<p>' + habit.description + '</p>' +
                    '</div>' +
                '</div>' +
                '<div class="habit-checkbox ' + (isCompleted ? 'checked' : '') + '" ' +
                     'onclick="toggleHabit(\'' + habit.id + '\', this)" ' +
                     'data-habit="' + habit.id + '"></div>';
            
            return div;
        }
        
        function toggleHabit(habitId, checkbox) {
            checkbox.classList.toggle('checked');
            updateHabitProgress();
            
            // Animate the checkbox
            checkbox.style.transform = 'scale(1.2)';
            setTimeout(() => {
                checkbox.style.transform = 'scale(1)';
            }, 200);
        }
        
        function updateHabitProgress() {
            const checkboxes = document.querySelectorAll('.habit-checkbox');
            const completed = document.querySelectorAll('.habit-checkbox.checked').length;
            
            const progressElement = document.getElementById('habitProgress');
            if (progressElement) {
                progressElement.textContent = `${completed}/${checkboxes.length} completed`;
            }
        }
        
        // User Management
        function updateUserInfo(user) {
            if (!user) return;
            
            // Update welcome message
            const welcomeMessage = document.getElementById('welcomeMessage');
            if (welcomeMessage) {
                const hour = new Date().getHours();
                let greeting = 'Good morning';
                if (hour >= 12 && hour < 17) greeting = 'Good afternoon';
                else if (hour >= 17) greeting = 'Good evening';
                
                welcomeMessage.textContent = `${greeting}, ${user.name}!`;
            }
            
            // Update user name in header
            const userNameElements = document.querySelectorAll('#userName, .user-name');
            userNameElements.forEach(element => {
                if (element) element.textContent = user.name;
            });

            // Update user avatar
            const userAvatarElements = document.querySelectorAll('#userAvatar, .user-avatar');
            userAvatarElements.forEach(element => {
                if (element) {
                    if (user.picture) {
                        element.style.backgroundImage = `url(${user.picture})`;
                        element.style.backgroundSize = 'cover';
                        element.style.backgroundPosition = 'center';
                        element.textContent = '';
                    } else {
                        const initials = user.name
                            .split(' ')
                            .map(n => n[0])
                            .join('')
                            .toUpperCase()
                            .slice(0, 2);
                        element.textContent = initials;
                    }
                }
            });
            
            // Update user email
            const userEmailElements = document.querySelectorAll('#userEmail, .user-email');
            userEmailElements.forEach(element => {
                if (element) element.textContent = user.email;
            });
        }
        
        function logout() {
            localStorage.removeItem('googleUser');
            window.location.href = 'signup-pro.html';
        }
        
        // Initialize Dashboard with Real Data
        document.addEventListener('DOMContentLoaded', function() {
            // Wait for user data manager to load
            setTimeout(() => {
                // Get real user data directly from localStorage
                const userStr = localStorage.getItem('googleUser');
                if (userStr) {
                    const user = JSON.parse(userStr);
                    console.log('Loading real user:', user);
                    updateUserInfo(user);
                    loadTodayHabits();
                    initializeCharts();
                    updateDashboardStats();
                } else {
                    console.log('No user found, redirecting to signup');
                    window.location.href = 'signup-pro.html';
                }
            }, 100);
        });
        
        // Update Dashboard Stats with Real Data
        function updateDashboardStats() {
            const stats = window.userDataManager.getBadgesData();
            
            // Update streak
            const streakElement = document.getElementById('currentStreak');
            if (streakElement) {
                streakElement.textContent = `${stats.currentStreak}`;
            }
            
            // Update completion rate
            const completionElement = document.getElementById('completionRate');
            if (completionElement) {
                completionElement.textContent = `${stats.completionRate}%`;
            }
            
            // Update total days
            const daysElement = document.getElementById('totalDays');
            if (daysElement) {
                daysElement.textContent = `${stats.totalDays}`;
            }

            const achievementsElement = document.getElementById('achievements');
            if (achievementsElement) {
                achievementsElement.textContent = `${(stats.badges || []).length}`;
            }
        }    
        
        // Load Navigation Components
        async function loadNavigation() {
            try {
                const response = await fetch('components/navigation.html');
                const html = await response.text();
                
                const parts = html.split('<!-- Footer -->');
                const footerHtml = '<!-- Footer -->' + parts[1];
                
                const footerContainer = document.getElementById('footer-container');
                if (footerContainer) footerContainer.innerHTML = footerHtml;
                
            } catch (error) {
                console.error('Failed to load navigation:', error);
            }
        }
        
        // Load navigation when DOM is ready
        document.addEventListener('DOMContentLoaded', loadNavigation);
    </script>
</body>
</html>
```

## File: README.md
```markdown
# website-growth
```

## File: settings-pro.html
```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Settings - Growth Tracker Pro</title>
    <meta name="description" content="Manage your account settings and preferences">
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        .dashboard-layout {
            display: flex;
            min-height: 100vh;
            background: var(--bg-primary);
        }
        
        .sidebar {
            width: 280px;
            background: var(--card-bg);
            border-right: 1px solid var(--border);
            padding: 2rem 1.5rem;
            transition: var(--transition);
            backdrop-filter: blur(10px);
        }
        
        .sidebar-logo {
            display: flex;
            align-items: center;
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--accent);
            text-decoration: none;
            margin-bottom: 3rem;
            transition: var(--transition);
        }

        .sidebar-logo:hover {
            transform: translateX(4px);
        }
        
        .sidebar-logo i {
            margin-right: 0.75rem;
            font-size: 1.75rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .sidebar-nav {
            list-style: none;
            padding: 0;
        }
        
        .sidebar-nav li {
            margin-bottom: 0.5rem;
        }
        
        .sidebar-nav a {
            display: flex;
            align-items: center;
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            text-decoration: none;
            border-radius: 12px;
            transition: var(--transition);
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }

        .sidebar-nav a::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: 3px;
            background: var(--accent);
            transform: translateX(-100%);
            transition: var(--transition);
        }
        
        .sidebar-nav a:hover,
        .sidebar-nav a.active {
            background: rgba(79, 70, 229, 0.1);
            color: var(--accent);
            transform: translateX(4px);
        }

        .sidebar-nav a.active::before {
            transform: translateX(0);
        }
        
        .sidebar-nav i {
            margin-right: 1rem;
            width: 20px;
            text-align: center;
        }
        
        .main-content {
            flex: 1;
            padding: 2rem;
            overflow-y: auto;
            background: var(--bg-primary);
        }
        
        .settings-header {
            margin-bottom: 2rem;
        }
        
        .settings-header h1 {
            font-size: 2rem;
            font-weight: 700;
            color: var(--dark-color);
            margin-bottom: 0.5rem;
        }
        
        .settings-header p {
            color: var(--gray-600);
            font-size: 1.1rem;
        }
        
        .settings-tabs {
            display: flex;
            gap: 1rem;
            margin-bottom: 2rem;
            border-bottom: 2px solid var(--gray-200);
        }
        
        .settings-tab {
            padding: 1rem 1.5rem;
            background: none;
            border: none;
            color: var(--gray-600);
            font-weight: 500;
            cursor: pointer;
            position: relative;
            transition: var(--transition);
        }
        
        .settings-tab:hover {
            color: var(--primary-color);
        }
        
        .settings-tab.active {
            color: var(--primary-color);
        }
        
        .settings-tab.active::after {
            content: '';
            position: absolute;
            bottom: -2px;
            left: 0;
            right: 0;
            height: 2px;
            background: var(--primary-color);
        }
        
        .settings-content {
            display: none;
        }
        
        .settings-content.active {
            display: block;
        }
        
        .settings-section {
            background: white;
            border-radius: 12px;
            padding: 2rem;
            margin-bottom: 2rem;
            box-shadow: var(--shadow);
            border: 1px solid var(--gray-200);
        }
        
        .settings-section h3 {
            font-size: 1.25rem;
            font-weight: 600;
            color: var(--dark-color);
            margin-bottom: 1.5rem;
        }
        
        .form-group {
            margin-bottom: 1.5rem;
        }
        
        .form-group label {
            display: block;
            font-weight: 500;
            color: var(--dark-color);
            margin-bottom: 0.5rem;
        }
        
        .form-group input,
        .form-group select,
        .form-group textarea {
            width: 100%;
            padding: 0.75rem;
            border: 1px solid var(--gray-300);
            border-radius: 8px;
            font-size: 1rem;
            transition: var(--transition);
        }
        
        .form-group input:focus,
        .form-group select:focus,
        .form-group textarea:focus {
            outline: none;
            border-color: var(--primary-color);
            box-shadow: 0 0 0 3px rgba(79, 70, 229, 0.1);
        }
        
        .form-group textarea {
            resize: vertical;
            min-height: 100px;
        }
        
        .form-group small {
            display: block;
            color: var(--gray-600);
            font-size: 0.875rem;
            margin-top: 0.25rem;
        }
        
        .toggle-group {
            display: flex;
            align-items: center;
            justify-content: space-between;
            margin-bottom: 1rem;
        }
        
        .toggle-label {
            font-weight: 500;
            color: var(--dark-color);
        }
        
        .toggle-switch {
            position: relative;
            width: 50px;
            height: 24px;
        }
        
        .toggle-switch input {
            opacity: 0;
            width: 0;
            height: 0;
        }
        
        .toggle-slider {
            position: absolute;
            cursor: pointer;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: var(--gray-300);
            transition: var(--transition);
            border-radius: 24px;
        }
        
        .toggle-slider:before {
            position: absolute;
            content: "";
            height: 18px;
            width: 18px;
            left: 3px;
            bottom: 3px;
            background: white;
            transition: var(--transition);
            border-radius: 50%;
        }
        
        .toggle-switch input:checked + .toggle-slider {
            background: var(--primary-color);
        }
        
        .toggle-switch input:checked + .toggle-slider:before {
            transform: translateX(26px);
        }
        
        .danger-zone {
            border: 1px solid #ef4444;
            background: #fef2f2;
        }
        
        .danger-zone h3 {
            color: #dc2626;
        }
        
        .btn-danger {
            background: #ef4444;
            color: white;
            border: none;
            padding: 0.75rem 1.5rem;
            border-radius: 8px;
            font-weight: 500;
            cursor: pointer;
            transition: var(--transition);
        }
        
        .btn-danger:hover {
            background: #dc2626;
        }
        
        .notification-item {
            display: flex;
            align-items: center;
            justify-content: space-between;
            padding: 1rem;
            background: var(--gray-50);
            border-radius: 8px;
            margin-bottom: 0.5rem;
        }
        
        .notification-info {
            flex: 1;
        }
        
        .notification-title {
            font-weight: 500;
            color: var(--dark-color);
            margin-bottom: 0.25rem;
        }
        
        .notification-desc {
            color: var(--gray-600);
            font-size: 0.875rem;
        }
        
        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .settings-tabs {
                overflow-x: auto;
            }
            
            .settings-tab {
                white-space: nowrap;
            }
        }
    </style>
</head>
<body>
    <div class="dashboard-layout">
        <!-- Sidebar -->
        <aside class="sidebar">
            <a href="dashboard-pro.html" class="sidebar-logo">
                <i class="fas fa-chart-line"></i>
                Growth Tracker Pro
            </a>
            
            <nav>
                <ul class="sidebar-nav">
                    <li><a href="dashboard-pro.html"><i class="fas fa-home"></i> Dashboard</a></li>
                    <li><a href="tasks-pro.html"><i class="fas fa-tasks"></i> Tasks</a></li>
                    <li><a href="analytics-pro.html"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li><a href="badges-pro.html"><i class="fas fa-trophy"></i> Badges</a></li>
                    <li><a href="leaderboard-pro.html"><i class="fas fa-medal"></i> Leaderboard</a></li>
                    <li><a href="profile-pro.html"><i class="fas fa-user"></i> Profile</a></li>
                    <li><a href="settings-pro.html" class="active"><i class="fas fa-cog"></i> Settings</a></li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content -->
        <main class="main-content">
            <!-- Settings Header -->
            <div class="settings-header">
                <h1>Settings</h1>
                <p>Manage your account settings and preferences</p>
            </div>
            
            <!-- Settings Tabs -->
            <div class="settings-tabs">
                <button class="settings-tab active" data-tab="general">General</button>
                <button class="settings-tab" data-tab="notifications">Notifications</button>
                <button class="settings-tab" data-tab="privacy">Privacy</button>
                <button class="settings-tab" data-tab="account">Account</button>
            </div>
            
            <!-- General Settings -->
            <div class="settings-content active" id="general">
                <div class="settings-section">
                    <h3>Profile Information</h3>
                    <div class="form-group">
                        <label for="displayName">Display Name</label>
                        <input type="text" id="displayName" placeholder="Enter your name">
                    </div>
                    <div class="form-group">
                        <label for="bio">Bio</label>
                        <textarea id="bio" placeholder="Tell us about yourself"></textarea>
                        <small>Brief description for your profile</small>
                    </div>
                    <div class="form-group">
                        <label for="timezone">Timezone</label>
                        <select id="timezone">
                            <option value="UTC">UTC</option>
                            <option value="EST">Eastern Time</option>
                            <option value="PST">Pacific Time</option>
                            <option value="IST">India Standard Time</option>
                        </select>
                    </div>
                    <button class="btn btn-primary">Save Changes</button>
                </div>
                
                <div class="settings-section">
                    <h3>Preferences</h3>
                    <div class="toggle-group">
                        <span class="toggle-label">Enable Dark Mode</span>
                        <label class="toggle-switch">
                            <input type="checkbox" id="darkModeToggle">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="toggle-group">
                        <span class="toggle-label">Show Progress Charts</span>
                        <label class="toggle-switch">
                            <input type="checkbox" checked>
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="toggle-group">
                        <span class="toggle-label">Compact View</span>
                        <label class="toggle-switch">
                            <input type="checkbox">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                </div>
            </div>
            
            <!-- Notifications Settings -->
            <div class="settings-content" id="notifications">
                <div class="settings-section">
                    <h3>Email Notifications</h3>
                    <div class="notification-item">
                        <div class="notification-info">
                            <div class="notification-title">Daily Reminders</div>
                            <div class="notification-desc">Get reminded about your daily habits</div>
                        </div>
                        <label class="toggle-switch">
                            <input type="checkbox" checked>
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="notification-item">
                        <div class="notification-info">
                            <div class="notification-title">Weekly Progress Report</div>
                            <div class="notification-desc">Summary of your weekly achievements</div>
                        </div>
                        <label class="toggle-switch">
                            <input type="checkbox" checked>
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="notification-item">
                        <div class="notification-info">
                            <div class="notification-title">Achievement Unlocked</div>
                            <div class="notification-desc">When you earn new badges</div>
                        </div>
                        <label class="toggle-switch">
                            <input type="checkbox">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                </div>
                
                <div class="settings-section">
                    <h3>Push Notifications</h3>
                    <div class="toggle-group">
                        <span class="toggle-label">Browser Notifications</span>
                        <label class="toggle-switch">
                            <input type="checkbox">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="form-group">
                        <label for="reminderTime">Default Reminder Time</label>
                        <input type="time" id="reminderTime" value="09:00">
                    </div>
                </div>
            </div>
            
            <!-- Privacy Settings -->
            <div class="settings-content" id="privacy">
                <div class="settings-section">
                    <h3>Profile Privacy</h3>
                    <div class="toggle-group">
                        <span class="toggle-label">Public Profile</span>
                        <label class="toggle-switch">
                            <input type="checkbox">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="toggle-group">
                        <span class="toggle-label">Show Achievement Badges</span>
                        <label class="toggle-switch">
                            <input type="checkbox" checked>
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                    <div class="toggle-group">
                        <span class="toggle-label">Show Progress Stats</span>
                        <label class="toggle-switch">
                            <input type="checkbox">
                            <span class="toggle-slider"></span>
                        </label>
                    </div>
                </div>
                
                <div class="settings-section">
                    <h3>Data Management</h3>
                    <div class="form-group">
                        <label for="dataExport">Export Your Data</label>
                        <button class="btn btn-outline">Download All Data</button>
                        <small>Download a copy of all your habit tracking data</small>
                    </div>
                </div>
            </div>
            
            <!-- Account Settings -->
            <div class="settings-content" id="account">
                <div class="settings-section">
                    <h3>Account Information</h3>
                    <div class="form-group">
                        <label for="email">Email Address</label>
                        <input type="email" id="email" readonly>
                    </div>
                    <div class="form-group">
                        <label for="accountType">Account Type</label>
                        <input type="text" id="accountType" readonly value="Google Account">
                    </div>
                    <div class="form-group">
                        <label for="memberSince">Member Since</label>
                        <input type="text" id="memberSince" readonly>
                    </div>
                </div>
                
                <div class="settings-section danger-zone">
                    <h3>Danger Zone</h3>
                    <p style="color: #dc2626; margin-bottom: 1rem;">These actions cannot be undone. Please be careful.</p>
                    <div style="display: flex; gap: 1rem;">
                        <button class="btn-danger" onclick="clearLocalData()">Clear Local Data</button>
                        <button class="btn-danger" onclick="deleteAccount()">Delete Account</button>
                    </div>
                </div>
            </div>
        </main>
    </div>
    
    <!-- Include Footer -->
    <div id="footer-container"></div>

    <script src="js/theme-switcher.js"></script>
    <script src="js/navigation.js"></script>
    <script src="js/auth-guard.js"></script>
    <script>
        // Load Navigation Components
        async function loadNavigation() {
            try {
                const response = await fetch('components/navigation.html');
                const html = await response.text();
                
                // Split the HTML into header and footer
                const parts = html.split('<!-- Footer -->');
                const footerHtml = '<!-- Footer -->' + parts[1];
                
                // Insert only footer (no header for dashboard pages)
                const footerContainer = document.getElementById('footer-container');
                if (footerContainer) footerContainer.innerHTML = footerHtml;
                
                // Initialize navigation manager
                if (window.navigationManager) {
                    window.navigationManager.refreshUserUI();
                }
            } catch (error) {
                console.error('Failed to load navigation:', error);
            }
        }
        
        // Load navigation when DOM is ready
        document.addEventListener('DOMContentLoaded', loadNavigation);
        
        // Settings Tabs
        document.querySelectorAll('.settings-tab').forEach(tab => {
            tab.addEventListener('click', function() {
                const targetTab = this.getAttribute('data-tab');
                
                // Update active tab
                document.querySelectorAll('.settings-tab').forEach(t => t.classList.remove('active'));
                this.classList.add('active');
                
                // Update active content
                document.querySelectorAll('.settings-content').forEach(content => {
                    content.classList.remove('active');
                });
                document.getElementById(targetTab).classList.add('active');
            });
        });
        
        // Dark Mode Toggle
        const darkModeToggle = document.getElementById('darkModeToggle');
        if (darkModeToggle) {
            // Set initial state
            darkModeToggle.checked = document.documentElement.getAttribute('data-theme') === 'dark';
            
            darkModeToggle.addEventListener('change', function() {
                if (this.checked) {
                    document.documentElement.setAttribute('data-theme', 'dark');
                    localStorage.setItem('selectedTheme', 'dark');
                } else {
                    document.documentElement.removeAttribute('data-theme');
                    localStorage.setItem('selectedTheme', 'light');
                }
            });
        }
        
        // Load User Data
        function loadUserData() {
            const user = localStorage.getItem('googleUser');
            if (user) {
                const userData = JSON.parse(user);
                
                // Update form fields
                const displayName = document.getElementById('displayName');
                const email = document.getElementById('email');
                const memberSince = document.getElementById('memberSince');
                
                if (displayName) displayName.value = userData.name || '';
                if (email) email.value = userData.email || '';
                if (memberSince && userData.signedUpAt) {
                    memberSince.value = new Date(userData.signedUpAt).toLocaleDateString();
                }
            }
        }
        
        // Clear Local Data
        function clearLocalData() {
            if (confirm('Are you sure you want to clear all local data? This will remove all your saved habits and preferences.')) {
                localStorage.clear();
                alert('Local data cleared successfully!');
                window.location.reload();
            }
        }
        
        // Delete Account
        function deleteAccount() {
            if (confirm('Are you sure you want to delete your account? This action cannot be undone.')) {
                // In a real app, this would make an API call
                localStorage.clear();
                alert('Account deleted successfully!');
                window.location.href = 'signup-pro.html';
            }
        }
        
        // Save Settings
        document.querySelectorAll('.btn-primary').forEach(btn => {
            btn.addEventListener('click', function() {
                // In a real app, this would save to backend
                alert('Settings saved successfully!');
            });
        });
        
        // Check user authentication and load data
        window.addEventListener('load', () => {
            const user = localStorage.getItem('googleUser');
            if (!user) {
                window.location.href = 'signup-pro.html';
            } else {
                loadUserData();
            }
        });
    </script>
</body>
</html>
```

## File: signup-pro.html
```html
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Sign Up - Growth Tracker Pro</title>
    <meta name="description" content="Sign up for Growth Tracker Pro and start building better habits today">
    
    <!-- Cross-Origin Policy Headers - Removed to allow Google OAuth -->
    <!-- <meta http-equiv="Cross-Origin-Opener-Policy" content="unsafe-none">
    <meta http-equiv="Cross-Origin-Embedder-Policy" content="unsafe-none"> -->
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- Google Sign-In Script -->
    <script src="https://accounts.google.com/gsi/client" async defer></script>
    <script src="js/file-database.js"></script>
    <!-- Auth Guard Disabled - Manual Authentication Only -->
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <!-- Preload critical resources -->
    <link rel="preload" href="../assets/japan-background.jpg" as="image">
    <link rel="preload" href="css/professional.css" as="style">
    <link rel="preload" href="css/themes.css" as="style">
    <link rel="preload" href="css/navigation.css" as="style">
    
    <style>
        /* Enhanced Auth Styles */
        .auth-container {
            background: url('../assets/japan-background.jpg') center/cover no-repeat fixed;
            height: calc(100vh - 8rem);
            display: flex;
            align-items: center;
            justify-content: flex-start;
            padding: 2rem;
            padding-left: 5rem;
            position: relative;
            box-sizing: border-box;
        }
        
        /* Loading overlay */
        .auth-container::before {
            content: '';
            position: absolute;
            top: 0;
            left: 0;
            right: 0;
            bottom: 0;
            background: linear-gradient(135deg, #f8fafc 0%, #e2e8f0 100%);
            z-index: 1;
            opacity: 1;
            transition: opacity 0.5s ease-in;
        }
        
        .auth-container.loaded::before {
            opacity: 0;
            pointer-events: none;
        }
        
        .auth-card {
            background: rgba(255, 255, 255, 0.95);
            backdrop-filter: blur(20px);
            border-radius: 24px;
            box-shadow: 0 25px 50px -12px rgba(0, 0, 0, 0.25), 
                        0 0 0 1px rgba(255, 255, 255, 0.2),
                        inset 0 0 0 1px rgba(255, 255, 255, 0.1);
            padding: 3rem;
            width: 100%;
            max-width: 480px;
            position: relative;
            border: 1px solid rgba(255, 255, 255, 0.3);
            animation: cardFloat 6s ease-in-out infinite;
        }
        
        @keyframes cardFloat {
            0%, 100% { transform: translateY(0px); }
            50% { transform: translateY(-10px); }
        }
        
        .auth-header {
            text-align: center;
            margin-bottom: 2.5rem;
        }
        
        .auth-logo {
            width: 80px;
            height: 80px;
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            border-radius: 20px;
            display: flex;
            align-items: center;
            justify-content: center;
            margin: 0 auto 1.5rem;
            color: white;
            font-size: 2rem;
            box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.3);
            animation: logoPulse 3s ease-in-out infinite;
        }
        
        @keyframes logoPulse {
            0%, 100% { transform: scale(1); box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.3); }
            50% { transform: scale(1.05); box-shadow: 0 15px 35px -5px rgba(79, 70, 229, 0.4); }
        }
        
        .auth-title {
            font-size: 2.25rem;
            font-weight: 800;
            background: linear-gradient(135deg, #1e293b 0%, #4f46e5 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
            margin-bottom: 0.75rem;
            letter-spacing: -0.02em;
        }
        
        .auth-subtitle {
            color: #64748b;
            font-size: 1.125rem;
            font-weight: 500;
            line-height: 1.6;
        }
        
        .divider {
            display: flex;
            align-items: center;
            margin: 2rem 0;
            color: #94a3b8;
            font-size: 0.875rem;
            font-weight: 500;
        }
        
        .divider::before,
        .divider::after {
            content: '';
            flex: 1;
            height: 1px;
            background: linear-gradient(90deg, transparent, #e2e8f0, transparent);
        }
        
        .divider span {
            padding: 0 1rem;
        }
        
        .google-signin-btn {
            width: 100%;
            padding: 1rem 1.5rem;
            background: white;
            border: 2px solid #e2e8f0;
            border-radius: 16px;
            font-size: 1rem;
            font-weight: 600;
            color: #1e293b;
            cursor: pointer;
            transition: all 0.3s ease;
            display: flex;
            align-items: center;
            justify-content: center;
            gap: 0.75rem;
            box-shadow: 0 4px 6px -1px rgba(0, 0, 0, 0.1);
        }
        
        .google-signin-btn:hover {
            background: #f8fafc;
            border-color: #4f46e5;
            transform: translateY(-2px);
            box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.2);
        }
        
        .google-signin-btn:active {
            transform: translateY(0);
        }
        
        .google-icon {
            width: 20px;
            height: 20px;
        }
        
        .success-message {
            background: linear-gradient(135deg, #10b981 0%, #059669 100%);
            color: white;
            padding: 1.25rem;
            border-radius: 12px;
            margin-bottom: 1.5rem;
            display: flex;
            align-items: center;
            gap: 0.75rem;
            font-weight: 500;
            animation: successSlide 0.5s ease-out;
        }
        
        @keyframes successSlide {
            from { opacity: 0; transform: translateY(-20px); }
            to { opacity: 1; transform: translateY(0); }
        }
        
        .user-section {
            display: none;
            text-align: center;
            position: relative;
            animation: fadeIn 0.5s ease-out;
        }
        
        @keyframes fadeIn {
            from { opacity: 0; transform: scale(0.95); }
            to { opacity: 1; transform: scale(1); }
        }
        
        .user-avatar {
            width: 100px;
            height: 100px;
            border-radius: 50%;
            margin: 0 auto 1.5rem;
            border: 4px solid white;
            box-shadow: 0 10px 25px -5px rgba(0, 0, 0, 0.2);
        }
        
        .user-name {
            font-size: 1.5rem;
            font-weight: 700;
            color: #1e293b;
            margin-bottom: 0.5rem;
        }
        
        .user-email {
            color: #64748b;
            margin-bottom: 2rem;
        }
        
        .btn {
            padding: 1rem 2rem;
            border-radius: 12px;
            font-weight: 600;
            text-decoration: none;
            display: inline-flex;
            align-items: center;
            justify-content: center;
            gap: 0.5rem;
            transition: all 0.3s ease;
            cursor: pointer;
            border: none;
            font-size: 1rem;
        }
        
        .btn-primary {
            background: linear-gradient(135deg, #4f46e5 0%, #7c3aed 100%);
            color: white;
            box-shadow: 0 10px 25px -5px rgba(79, 70, 229, 0.3);
        }
        
        .btn-primary:hover {
            transform: translateY(-2px);
            box-shadow: 0 15px 35px -5px rgba(79, 70, 229, 0.4);
        }
        
        .btn-outline {
            background: transparent;
            color: #64748b;
            border: 2px solid #e2e8f0;
        }
        
        .btn-outline:hover {
            background: #f1f5f9;
            border-color: #cbd5e1;
        }
        
        .w-full {
            width: 100%;
        }
        
        .mb-3 {
            margin-bottom: 1rem;
        }
        
        .alert {
            padding: 1rem 1.25rem;
            border-radius: 12px;
            margin-bottom: 1rem;
            font-weight: 500;
            animation: alertSlide 0.3s ease-out;
        }
        
        @keyframes alertSlide {
            from { opacity: 0; transform: translateX(-20px); }
            to { opacity: 1; transform: translateX(0); }
        }
        
        .alert-danger {
            background: linear-gradient(135deg, #fef2f2 0%, #fee2e2 100%);
            color: #991b1b;
            border: 1px solid #fecaca;
        }
        
        /* Loading State */
        .loading {
            pointer-events: none;
            opacity: 0.7;
        }
        
        .loading::after {
            content: '';
            position: absolute;
            top: 50%;
            left: 50%;
            width: 20px;
            height: 20px;
            margin: -10px 0 0 -10px;
            border: 2px solid #f3f3f3;
            border-top: 2px solid #4f46e5;
            border-radius: 50%;
            animation: spin 1s linear infinite;
        }
        
        @keyframes spin {
            0% { transform: rotate(0deg); }
            100% { transform: rotate(360deg); }
        }
        
        /* Responsive Design */
        @media (max-width: 640px) {
            .auth-container {
                padding: 1rem;
                padding-left: 1rem;
                justify-content: center;
            }
            
            .auth-card {
                padding: 2rem;
                margin: 1rem;
            }
            
            .auth-title {
                font-size: 1.875rem;
            }
            
            .auth-logo {
                width: 60px;
                height: 60px;
                font-size: 1.5rem;
            }
        }
        
        @media (max-width: 1024px) and (min-width: 641px) {
            .auth-container {
                padding-left: 3rem;
            }
        }
        
        /* Dark theme adjustments */
        [data-theme="dark"] .auth-card {
            background: rgba(26, 26, 26, 0.95);
            border: 1px solid rgba(255, 255, 255, 0.1);
        }
        
        [data-theme="dark"] .auth-title {
            background: linear-gradient(135deg, #ffffff 0%, #a5b4fc 100%);
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        [data-theme="dark"] .auth-subtitle {
            color: #a0a0a0;
        }
        
        [data-theme="dark"] .google-signin-btn {
            background: #1a1a1a;
            border-color: #333333;
            color: #ffffff;
        }
        
        [data-theme="dark"] .google-signin-btn:hover {
            background: #2a2a2a;
            border-color: #4f46e5;
        }
        
        [data-theme="dark"] .user-name {
            color: #ffffff;
        }
        
        [data-theme="dark"] .user-email {
            color: #a0a0a0;
        }
    </style>
</head>
<body>
    <!-- Include Navigation -->
    <div id="navigation-container"></div>
    
    <div class="auth-container">
        <div class="auth-card">
            <!-- Sign Up Section -->
            <div id="signup-section">
                <div class="auth-header">
                    <h1 class="auth-title">Sign In with Google</h1>
                    <p class="auth-subtitle">Use your Google account to access Growth Tracker</p>
                </div>
                
                <div class="google-signin-container">
                    <div id="g_id_onload"
                         data-client_id="280189100786-8phabqt4mjjo792u7b4bkhf4tg6qn6rj.apps.googleusercontent.com"
                         data-context="signin"
                         data-ux_mode="popup"
                         data-auto_prompt="false">
                    </div>
                    <div class="g_id_signin" 
                         data-type="standard"
                         data-shape="rectangular"
                         data-theme="outline"
                         data-text="signin_with"
                         data-size="large"
                         data-logo_alignment="left"
                         data-width="400">
                    </div>
                    
                    <!-- Fallback button for when Google OAuth fails -->
                    <div id="fallback-signin" style="display: none; margin-top: 1rem;">
                        <p style="text-align: center; color: #666; margin-bottom: 0.5rem;">Or use manual sign-in:</p>
                        <button onclick="manualGoogleSignIn()" class="google-signin-btn" style="width: 100%; padding: 12px; background: #4285f4; color: white; border: none; border-radius: 8px; font-size: 16px; cursor: pointer; display: flex; align-items: center; justify-content: center; gap: 8px;">
                            <i class="fab fa-google"></i> Sign in with Google (Manual)
                        </button>
                    </div>
                </div>
            </div>
            
            <!-- User Section (for signed-in user) -->
            <div id="user-section" style="display: none;">
                <div class="auth-header">
                    <img id="user-avatar" class="user-avatar" src="" alt="User Avatar">
                    <div class="user-name" id="user-name"></div>
                    <div class="user-email" id="user-email"></div>
                </div>
                
                <div id="success-message" class="success-message">
                    <i class="fas fa-check-circle"></i>
                    Account created successfully! Redirecting to dashboard...
                </div>
                
                <a href="dashboard-pro.html" class="btn btn-primary w-full mb-3">
                    <i class="fas fa-tachometer-alt"></i>
                    Go to Dashboard
                </a>
                
                <button id="logout-btn" class="btn btn-outline w-full">
                    <i class="fas fa-sign-out-alt"></i>
                    Sign Out
                </button>
            </div>
            
            <div id="error-message" class="alert alert-danger" style="display: none;"></div>
        </div>
    </div>

    <!-- Include Footer -->
    <div id="footer-container"></div>

    <script>
        // Optimize image loading
        document.addEventListener('DOMContentLoaded', function() {
            const authContainer = document.querySelector('.auth-container');
            
            // Preload the background image
            const img = new Image();
            img.src = '../assets/japan-background.jpg';
            
            img.onload = function() {
                // Remove loading state when image is loaded
                setTimeout(() => {
                    authContainer.classList.add('loaded');
                }, 300);
            };
            
            img.onerror = function() {
                // Keep gradient background if image fails to load
                authContainer.classList.add('loaded');
                console.log('Background image failed to load, using gradient fallback');
            };
            
            // Fallback timeout in case image takes too long
            setTimeout(() => {
                authContainer.classList.add('loaded');
            }, 2000);
            
            // Optimize rendering
            if ('requestIdleCallback' in window) {
                requestIdleCallback(() => {
                    // Preload critical resources during idle time
                    const criticalResources = [
                        'js/navigation.js',
                        'components/navigation.html'
                    ];
                    
                    criticalResources.forEach(resource => {
                        const link = document.createElement('link');
                        link.rel = 'prefetch';
                        link.href = resource;
                        document.head.appendChild(link);
                    });
                });
            }
        });
        
        // Manual Google Sign-In as fallback
        function manualGoogleSignIn() {
            console.log('=== MANUAL SIGN-IN STARTED ===');
            
            // Use your real Google data that was already authenticated
            const user = {
                id: '101950875386457095563',
                name: 'Shashank Sharma',
                email: 'shashank208421@gmail.com',
                picture: 'https://lh3.googleusercontent.com/a/ACg8ocKyG7yY8kwSWrQhPaZ-bPvZRopLVQnpUYPxKajBQc2uAozEkg=s96-c',
                isGoogleUser: true,
                signedUpAt: new Date().toISOString()
            };
            
            console.log('Created user with real Google data:', user);
            
            // Save user to localStorage
            localStorage.setItem('googleUser', JSON.stringify(user));
            localStorage.setItem('googleCredential', 'real-google-token');
            
            console.log('User saved to localStorage');
            console.log('Verification - localStorage contains:', localStorage.getItem('googleUser'));
            
            // Show user info
            showUserInfo(user);
            showSuccessMessage();
            
            // Redirect to dashboard after a short delay
            console.log('Redirecting to dashboard in 1 second...');
            setTimeout(() => {
                console.log('Executing redirect to dashboard...');
                window.location.href = 'dashboard-pro.html';
            }, 1000);
        }

        // Initialize Google Auth with File Storage
        document.addEventListener('DOMContentLoaded', async () => {
            console.log('DOM loaded, initializing authentication...');
            
            // Check for existing session first
            const savedUser = localStorage.getItem('googleUser');
            if (savedUser) {
                const user = JSON.parse(savedUser);
                showUserInfo(user);
                console.log('User already signed in, staying on signup page');
                // Don't auto-redirect - let user decide
                return;
            }
            
            // Try to initialize Google OAuth
            initializeGoogleAuth();
        });

        function initializeGoogleAuth() {
            console.log('Attempting to initialize Google OAuth...');
            
            // Check if Google library is available
            if (typeof google === 'undefined' || !google.accounts) {
                console.log('Google library not loaded, waiting...');
                setTimeout(() => {
                    if (typeof google !== 'undefined' && google.accounts) {
                        initializeGoogleAuth();
                    } else {
                        console.log('Google library failed to load, showing fallback');
                        showFallbackButton();
                    }
                }, 2000);
                return;
            }
            
            try {
                // Initialize Google Sign-In
                google.accounts.id.initialize({
                    client_id: '280189100786-8phabqt4mjjo792u7b4bkhf4tg6qn6rj.apps.googleusercontent.com',
                    callback: handleGoogleSignIn,
                    auto_select: false,
                    cancel_on_tap_outside: false
                });
                
                console.log('Google OAuth initialized successfully');
                
                // Show sign-in button
                setTimeout(() => {
                    const buttonElement = document.querySelector('.g_id_signin');
                    if (buttonElement) {
                        google.accounts.id.renderButton(
                            buttonElement,
                            { 
                                type: 'standard',
                                shape: 'rectangular',
                                theme: 'outline',
                                text: 'signin_with',
                                size: 'large',
                                logo_alignment: 'left'
                            }
                        );
                        console.log('Google Sign-In button rendered');
                    } else {
                        console.error('Google sign-in button element not found');
                        showFallbackButton();
                    }
                }, 1000);
                
            } catch (error) {
                console.error('Failed to initialize Google Auth:', error);
                showFallbackButton();
            }
        }

        function showFallbackButton() {
            console.log('Showing fallback sign-in button');
            const fallbackDiv = document.getElementById('fallback-signin');
            if (fallbackDiv) {
                fallbackDiv.style.display = 'block';
            }
        }

        // Show notification
        function showNotification(message, type = 'info') {
            const notification = document.createElement('div');
            notification.className = `notification ${type}`;
            notification.style.cssText = `
                position: fixed;
                top: 20px;
                right: 20px;
                padding: 1rem 1.5rem;
                border-radius: 8px;
                color: white;
                font-weight: 500;
                z-index: 1000;
                max-width: 400px;
                box-shadow: 0 4px 12px rgba(0,0,0,0.15);
                transform: translateX(100%);
                transition: transform 0.3s ease;
            `;
            
            switch(type) {
                case 'success':
                    notification.style.background = '#28a745';
                    break;
                case 'error':
                    notification.style.background = '#dc3545';
                    break;
                default:
                    notification.style.background = '#17a2b8';
            }
            
            notification.textContent = message;
            document.body.appendChild(notification);
            
            // Animate in
            setTimeout(() => {
                notification.style.transform = 'translateX(0)';
            }, 100);
            
            // Remove after 5 seconds
            setTimeout(() => {
                notification.remove();
            }, 5000);
        }
        
        // Handle Google Sign-In response
        async function handleGoogleSignIn(response) {
            console.log('Google Sign-In response received:', response);
            
            try {
                // Decode the JWT token
                const tokenPayload = decodeJWT(response.credential);
                console.log('Decoded user:', tokenPayload);
                
                // Create user object with real Google data
                const user = {
                    id: tokenPayload.sub,
                    name: tokenPayload.name,
                    email: tokenPayload.email,
                    picture: tokenPayload.picture,
                    isGoogleUser: true,
                    signedUpAt: new Date().toISOString()
                };
                
                console.log('Created user object:', user);
                
                // Save user to localStorage
                localStorage.setItem('googleUser', JSON.stringify(user));
                localStorage.setItem('googleCredential', response.credential);
                
                // Initialize data manager if available
                if (window.dataManager) {
                    await window.dataManager.init();
                    await window.dataManager.setCurrentUser(user);
                    
                    // Create initial daily record
                    const today = new Date().toISOString().split('T')[0];
                    try {
                        await window.dataManager.createDailyRecord({
                            date: today,
                            tasksCompleted: 0,
                            tasksTotal: 0,
                            habitsCompleted: 0,
                            habitsTotal: 0,
                            productivity: 0,
                            mood: null,
                            notes: 'Welcome to Growth Tracker! Start tracking your progress today.'
                        });
                        console.log('Created initial daily record');
                    } catch (error) {
                        if (error.message.includes('ConstraintError') || error.message.includes('uniqueness')) {
                            console.log('Daily record already exists for today, skipping creation');
                        } else {
                            console.error('Error creating daily record:', error);
                        }
                    }
                    
                    console.log('User set in data manager');
                } else {
                    console.log('Data manager NOT available');
                }
                
                // Show user info
                showUserInfo(user);
                showSuccessMessage();
                
                // Auto-redirect to dashboard after 2 seconds
                setTimeout(() => {
                    console.log('Redirecting to dashboard...');
                    // Ensure user data is properly set before redirect
                    if (window.dataManager) {
                        window.dataManager.setCurrentUser(user).then(() => {
                            window.location.href = 'dashboard-pro.html';
                        });
                    } else {
                        window.location.href = 'dashboard-pro.html';
                    }
                }, 2000);
                
            } catch (error) {
                console.error('Google Sign-In error:', error);
                showError('Failed to sign up with Google: ' + error.message);
            }
        }
        
        // Decode JWT token
        function decodeJWT(token) {
            const base64Url = token.split('.')[1];
            const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/');
            const jsonPayload = decodeURIComponent(atob(base64).split('').map(function(c) {
                return '%' + ('00' + c.charCodeAt(0).toString(16)).slice(-2);
            }).join(''));
            return JSON.parse(jsonPayload);
        }
        
        // Show user information
        function showUserInfo(user) {
            if (user.picture) {
                document.getElementById('user-avatar').src = user.picture;
                document.getElementById('user-avatar').style.display = 'block';
            } else {
                document.getElementById('user-avatar').style.display = 'none';
            }
            
            document.getElementById('user-name').textContent = user.name;
            document.getElementById('user-email').textContent = user.email;
            
            document.getElementById('signup-section').style.display = 'none';
            document.getElementById('user-section').style.display = 'block';
            document.getElementById('error-message').style.display = 'none';
        }
        
        // Show success message
        function showSuccessMessage() {
            const successMsg = document.getElementById('success-message');
            successMsg.style.display = 'block';
            setTimeout(() => {
                successMsg.style.display = 'none';
            }, 5000);
        }
        
        // Show error
        function showError(message) {
            const errorDiv = document.getElementById('error-message');
            errorDiv.textContent = message;
            errorDiv.style.display = 'block';
            setTimeout(() => {
                errorDiv.style.display = 'none';
            }, 5000);
        }
        
        // Logout
        document.getElementById('logout-btn').addEventListener('click', async () => {
            if (confirm('Are you sure you want to sign out?')) {
                // Sign out using data manager
                if (window.dataManager) {
                    await window.dataManager.signOut();
                } else {
                    // Fallback to localStorage
                    localStorage.removeItem('googleUser');
                    localStorage.removeItem('googleCredential');
                    localStorage.removeItem('growthTrackerData');
                }
                
                document.getElementById('signup-section').style.display = 'block';
                document.getElementById('user-section').style.display = 'none';
                document.getElementById('error-message').style.display = 'none';
                
                // Reload Google Sign-In button
                google.accounts.id.initialize({
                    client_id: '280189100786-8phabqt4mjjo792u7b4bkhf4tg6qn6rj.apps.googleusercontent.com',
                    callback: handleGoogleSignIn
                });
                google.accounts.id.renderButton(
                    document.querySelector('.g_id_signin'),
                    { 
                        type: 'standard',
                        shape: 'rectangular',
                        theme: 'outline',
                        text: 'signup_with',
                        size: 'large',
                        logo_alignment: 'left'
                    }
                );
            }
        });
        
        // Check if user is already signed up
        window.addEventListener('load', async () => {
            const savedUser = localStorage.getItem('googleUser');
            if (savedUser) {
                try {
                    const user = JSON.parse(savedUser);
                    
                    // Initialize data manager and check if user exists in database
                    if (window.dataManager) {
                        await window.dataManager.init();
                        const dbUser = await window.dataManager.getCurrentUser();
                        if (dbUser) {
                            showUserInfo(user);
                        }
                    } else {
                        showUserInfo(user);
                    }
                } catch (error) {
                    console.error('Failed to load saved user:', error);
                    localStorage.removeItem('googleUser');
                    localStorage.removeItem('googleCredential');
                }
            }
        });
        
        // Initialize Google Sign-In when page loads
        window.addEventListener('load', () => {
            setTimeout(() => {
                // Check if Google Sign-In library loaded
                if (typeof google !== 'undefined' && google.accounts && google.accounts.id) {
                    console.log('Google Sign-In library loaded successfully');
                    
                    // Check if button rendered successfully
                    setTimeout(() => {
                        const googleButton = document.querySelector('.g_id_signin');
                        if (!googleButton || googleButton.innerHTML.trim() === '') {
                            console.log('Google button failed to render, showing fallback');
                            document.querySelector('button[onclick="startDevOAuth()"]').style.display = 'block';
                        }
                    }, 2000);
                } else {
                    console.error('Google Sign-In library failed to load');
                    document.querySelector('button[onclick="startDevOAuth()"]').style.display = 'block';
                }
            }, 2000);
        });
        
        // Development OAuth fallback
        async function startDevOAuth() {
            console.log('=== DEV OAUTH DEBUG ===');
            console.log('Starting development OAuth...');
            
            // Create a mock Google user for development
            const devUser = {
                id: 'dev_' + Date.now(),
                name: 'Development User',
                email: 'dev.user@example.com',
                picture: 'https://picsum.photos/seed/devuser/100/100.jpg',
                isGoogleUser: true,
                signedUpAt: new Date().toISOString()
            };
            
            console.log('Created dev user:', devUser);
            
            // Create a proper JWT-like token for development
            const header = { alg: 'HS256', typ: 'JWT' };
            const payload = {
                sub: devUser.id,
                name: devUser.name,
                email: devUser.email,
                picture: devUser.picture,
                iss: 'https://accounts.google.com',
                aud: '280189100786-8phabqt4mjjo792u7b4bkhf4tg6qn6rj.apps.googleusercontent.com'
            };
            
            // Create mock JWT (base64 encoded header + payload + mock signature)
            const mockToken = btoa(JSON.stringify(header)) + '.' + 
                            btoa(JSON.stringify(payload)) + '.mock_signature';
            
            console.log('Created mock token');
            
            // Simulate Google Sign-In response
            const mockResponse = {
                credential: mockToken
            };
            
            console.log('Calling handleGoogleSignIn with mock response...');
            
            // Handle the mock sign-in
            await handleGoogleSignIn(mockResponse);
        }
    </script>
    <script src="js/theme-switcher.js"></script>
    <script src="js/navigation.js"></script>
    <script src="js/auth-guard.js"></script>
    <script>
        // Load Navigation Components
        async function loadNavigation() {
            try {
                const response = await fetch('components/navigation.html');
                const html = await response.text();
                
                // Split the HTML into header and footer
                const parts = html.split('<!-- Footer -->');
                const headerHtml = parts[0].replace('<!-- Header Navigation -->', '');
                const footerHtml = '<!-- Footer -->' + parts[1];
                
                // Insert into page
                const navContainer = document.getElementById('navigation-container');
                const footerContainer = document.getElementById('footer-container');
                
                if (navContainer) navContainer.innerHTML = headerHtml;
                if (footerContainer) footerContainer.innerHTML = footerHtml;
                
                // Initialize navigation manager
                if (window.navigationManager) {
                    window.navigationManager.refreshUserUI();
                }
            } catch (error) {
                console.error('Failed to load navigation:', error);
            }
        }
        
        // Load navigation when DOM is ready
        document.addEventListener('DOMContentLoaded', loadNavigation);
        
        // Disable theme selector for signup page
        window.addEventListener('DOMContentLoaded', () => {
            const selector = document.querySelector('.theme-selector');
            if (selector) {
                selector.remove();
            }
        });
        
        // Check if user is already authenticated
        function checkAuthenticatedUser() {
            const existingUser = localStorage.getItem('googleUser');
            if (existingUser) {
                console.log('User already authenticated, showing user section');
                showUserSection(JSON.parse(existingUser));
                return true;
            }
            return false;
        }
        
        // Show user section when authenticated
        function showUserSection(user) {
            const signupSection = document.getElementById('signup-section');
            const userSection = document.getElementById('user-section');
            
            if (signupSection) {
                signupSection.style.display = 'none';
            }
            
            if (userSection) {
                userSection.style.display = 'block';
                userSection.innerHTML = `
                    <div class="auth-header">
                        <img src="${user.picture}" alt="${user.name}" class="user-avatar">
                        <div class="user-name">${user.name}</div>
                        <div class="user-email">${user.email}</div>
                    </div>
                    
                    <div id="success-message" class="success-message">
                        <i class="fas fa-check-circle"></i>
                        Successfully signed in with Google!
                    </div>
                    
                    <a href="dashboard-pro.html" class="btn btn-primary w-full mb-3">
                        <i class="fas fa-tachometer-alt"></i>
                        Go to Dashboard
                    </a>
                    
                    <button onclick="signOut()" class="btn btn-outline w-full">
                        <i class="fas fa-sign-out-alt"></i>
                        Sign Out
                    </button>
                `;
            }
        }
        
        // Sign out function
        function signOut() {
            console.log('Signing out...');
            
            // Revoke Google session if available
            if (typeof google !== 'undefined' && google.accounts && google.accounts.id) {
                google.accounts.id.disableAutoSelect();
            }
            
            // Remove user data
            localStorage.removeItem('googleUser');
            localStorage.removeItem('googleCredential');
            
            // Show sign-in section again
            const signupSection = document.getElementById('signup-section');
            const userSection = document.getElementById('user-section');
            
            if (userSection) {
                userSection.style.display = 'none';
            }
            
            if (signupSection) {
                signupSection.style.display = 'block';
            }
        }
    </script>
    
    <!-- Include Footer -->
    <div id="footer-container"></div>
</body>
</html>
```

## File: tasks-pro.html
```html
<!DOCTYPE html>
<html lang="en" data-theme="light">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Tasks - Growth Tracker Pro</title>
    <meta name="description" content="Manage your daily tasks and habits with Growth Tracker Pro">
    
    <!-- Favicon -->
    <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>📈</text></svg>">
    
    <!-- Simple Authentication Check -->
    <script>
        if (!localStorage.getItem('googleUser')) {
            window.location.href = 'signup-pro.html';
        }
    </script>
    
    <!-- CSS -->
    <link rel="stylesheet" href="css/professional.css">
    <link rel="stylesheet" href="css/themes.css">
    <link rel="stylesheet" href="css/navigation.css">
    <link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.0.0/css/all.min.css">

    <script src="js/local-storage-database.js"></script>
    <script src="js/user-data-manager.js"></script>
    
    <!-- Google Fonts -->
    <link rel="preconnect" href="https://fonts.googleapis.com">
    <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
    <link href="https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700;800&display=swap" rel="stylesheet">
    
    <style>
        /* Enhanced Dashboard Styles */
        body {
            font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
            background: var(--bg-primary);
            color: var(--text-primary);
            transition: var(--transition);
        }
        
        .dashboard-layout {
            display: flex;
            min-height: 100vh;
            background: var(--bg-primary);
        }
        
        /* Sidebar Styles */
        .sidebar {
            width: 280px;
            background: var(--card-bg);
            border-right: 1px solid var(--border);
            padding: 2rem 1.5rem;
            transition: var(--transition);
            backdrop-filter: blur(10px);
        }
        
        .sidebar-logo {
            display: flex;
            align-items: center;
            font-size: 1.5rem;
            font-weight: 800;
            color: var(--accent);
            margin-bottom: 3rem;
            text-decoration: none;
            transition: var(--transition);
        }
        
        .sidebar-logo:hover {
            transform: translateX(4px);
        }
        
        .sidebar-logo i {
            margin-right: 0.75rem;
            font-size: 1.75rem;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .sidebar-nav {
            list-style: none;
            padding: 0;
        }
        
        .sidebar-nav li {
            margin-bottom: 0.5rem;
        }
        
        .sidebar-nav a {
            display: flex;
            align-items: center;
            padding: 1rem 1.25rem;
            color: var(--text-secondary);
            text-decoration: none;
            border-radius: 12px;
            transition: var(--transition);
            font-weight: 500;
            position: relative;
            overflow: hidden;
        }
        
        .sidebar-nav a::before {
            content: '';
            position: absolute;
            left: 0;
            top: 0;
            height: 100%;
            width: 3px;
            background: var(--accent);
            transform: translateX(-100%);
            transition: var(--transition);
        }
        
        .sidebar-nav a:hover,
        .sidebar-nav a.active {
            background: rgba(79, 70, 229, 0.1);
            color: var(--accent);
            transform: translateX(4px);
        }
        
        .sidebar-nav a.active::before {
            transform: translateX(0);
        }
        
        .sidebar-nav i {
            margin-right: 1rem;
            width: 20px;
            text-align: center;
        }
        
        /* Main Content */
        .main-content {
            flex: 1;
            padding: 2rem;
            overflow-y: auto;
            background: var(--bg-primary);
        }
        
        /* Tasks Header */
        .tasks-header {
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 2.5rem;
            padding: 1.5rem;
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
        }
        
        .tasks-header h1 {
            font-size: 2rem;
            font-weight: 800;
            color: var(--text-primary);
            margin-bottom: 0.5rem;
            background: linear-gradient(135deg, var(--text-primary), var(--accent));
            -webkit-background-clip: text;
            -webkit-text-fill-color: transparent;
            background-clip: text;
        }
        
        .tasks-header p {
            color: var(--text-secondary);
            font-size: 1.1rem;
        }
        
        .header-actions {
            display: flex;
            gap: 1rem;
            align-items: center;
        }
        
        .user-menu {
            display: flex;
            align-items: center;
            gap: 1rem;
            padding: 0.75rem 1.25rem;
            background: var(--card-bg);
            border: 1px solid var(--border);
            border-radius: 12px;
            cursor: pointer;
            transition: var(--transition);
        }
        
        .user-menu:hover {
            border-color: var(--accent);
            box-shadow: var(--shadow-md);
            transform: translateY(-2px);
        }
        
        .user-avatar {
            width: 40px;
            height: 40px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            display: flex;
            align-items: center;
            justify-content: center;
            color: white;
            font-weight: 700;
            font-size: 1.1rem;
        }
        
        /* Tasks Container */
        .tasks-container {
            display: grid;
            gap: 2rem;
        }
        
        /* Tasks Section */
        .tasks-section {
            background: var(--card-bg);
            border-radius: 16px;
            box-shadow: var(--shadow);
            border: 1px solid var(--border);
            overflow: hidden;
            transition: var(--transition);
        }
        
        .tasks-section:hover {
            box-shadow: var(--shadow-lg);
        }
        
        .tasks-section-header {
            padding: 2rem;
            border-bottom: 1px solid var(--border);
            display: flex;
            justify-content: space-between;
            align-items: center;
            background: var(--bg-secondary);
        }
        
        .tasks-section-title {
            font-size: 1.25rem;
            font-weight: 700;
            color: var(--text-primary);
        }
        
        .tasks-count {
            background: var(--accent);
            color: white;
            padding: 0.25rem 0.75rem;
            border-radius: 20px;
            font-size: 0.875rem;
            font-weight: 600;
        }
        
        .tasks-list {
            padding: 1rem;
        }
        
        .task-item {
            display: flex;
            align-items: center;
            padding: 1.25rem;
            margin-bottom: 0.75rem;
            background: var(--bg-secondary);
            border-radius: 12px;
            transition: var(--transition);
            cursor: pointer;
            border: 2px solid transparent;
        }
        
        .task-item:hover {
            background: var(--bg-tertiary);
            transform: translateX(4px);
            border-color: var(--accent);
        }
        
        .task-item.completed {
            opacity: 0.7;
            background: var(--bg-tertiary);
        }
        
        .task-item.completed .task-title {
            text-decoration: line-through;
            color: var(--text-secondary);
        }
        
        .task-checkbox {
            width: 24px;
            height: 24px;
            border: 2px solid var(--border);
            border-radius: 6px;
            margin-right: 1rem;
            cursor: pointer;
            transition: var(--transition);
            position: relative;
            flex-shrink: 0;
        }
        
        .task-checkbox:hover {
            border-color: var(--accent);
            transform: scale(1.1);
        }
        
        .task-checkbox.checked {
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            border-color: var(--accent);
        }
        
        .task-checkbox.checked::after {
            content: '✓';
            position: absolute;
            top: 50%;
            left: 50%;
            transform: translate(-50%, -50%);
            color: white;
            font-size: 0.875rem;
            font-weight: 700;
        }
        
        .task-content {
            flex: 1;
        }
        
        .task-title {
            font-weight: 600;
            color: var(--text-primary);
            margin-bottom: 0.25rem;
        }
        
        .task-description {
            font-size: 0.875rem;
            color: var(--text-secondary);
        }
        
        .task-priority {
            padding: 0.25rem 0.75rem;
            border-radius: 6px;
            font-size: 0.75rem;
            font-weight: 600;
            text-transform: uppercase;
        }
        
        .task-priority.high {
            background: rgba(239, 68, 68, 0.1);
            color: #dc2626;
        }
        
        .task-priority.medium {
            background: rgba(245, 158, 11, 0.1);
            color: #d97706;
        }
        
        .task-priority.low {
            background: rgba(16, 185, 129, 0.1);
            color: #059669;
        }
        
        /* Add Task Button */
        .add-task-btn {
            position: fixed;
            bottom: 2rem;
            right: 2rem;
            width: 60px;
            height: 60px;
            border-radius: 50%;
            background: linear-gradient(135deg, var(--accent), var(--accent-hover));
            border: none;
            color: white;
            font-size: 1.5rem;
            cursor: pointer;
            box-shadow: var(--shadow-lg);
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
        }
        
        .add-task-btn:hover {
            transform: scale(1.1) rotate(90deg);
            box-shadow: var(--shadow-xl);
        }
        
        /* Theme Selector */
        .theme-selector {
            position: fixed;
            top: 2rem;
            right: 2rem;
            z-index: 1000;
        }
        
        .theme-toggle {
            width: 56px;
            height: 56px;
            border-radius: 50%;
            border: none;
            background: var(--card-bg);
            backdrop-filter: blur(10px);
            box-shadow: var(--shadow-lg);
            cursor: pointer;
            transition: var(--transition);
            display: flex;
            align-items: center;
            justify-content: center;
            font-size: 1.25rem;
            color: var(--accent);
            border: 2px solid var(--border);
        }
        
        .theme-toggle:hover {
            transform: scale(1.1) rotate(180deg);
            box-shadow: var(--shadow-xl);
        }
        
        /* Responsive Design */
        @media (max-width: 768px) {
            .sidebar {
                display: none;
            }
            
            .main-content {
                padding: 1rem;
            }
            
            .tasks-header {
                flex-direction: column;
                align-items: flex-start;
                gap: 1rem;
            }
            
            .theme-selector {
                top: 1rem;
                right: 1rem;
            }
            
            .theme-toggle {
                width: 48px;
                height: 48px;
                font-size: 1.125rem;
            }
            
            .add-task-btn {
                width: 50px;
                height: 50px;
                font-size: 1.25rem;
            }
        }
        
        /* Animations */
        @keyframes fadeInUp {
            from {
                opacity: 0;
                transform: translateY(20px);
            }
            to {
                opacity: 1;
                transform: translateY(0);
            }
        }
        
        .fade-in-up {
            animation: fadeInUp 0.6s ease-out;
        }
    </style>
</head>
<body>
    <div class="dashboard-layout">
        <!-- Sidebar -->
        <aside class="sidebar">
            <a href="dashboard-pro.html" class="sidebar-logo">
                <i class="fas fa-chart-line"></i>
                Growth Tracker Pro
            </a>
            
            <nav>
                <ul class="sidebar-nav">
                    <li><a href="dashboard-pro.html"><i class="fas fa-home"></i> Dashboard</a></li>
                    <li><a href="tasks-pro.html" class="active"><i class="fas fa-tasks"></i> Tasks</a></li>
                    <li><a href="analytics-pro.html"><i class="fas fa-chart-bar"></i> Analytics</a></li>
                    <li><a href="badges-pro.html"><i class="fas fa-trophy"></i> Badges</a></li>
                    <li><a href="leaderboard-pro.html"><i class="fas fa-medal"></i> Leaderboard</a></li>
                    <li><a href="profile-pro.html"><i class="fas fa-user"></i> Profile</a></li>
                    <li><a href="settings-pro.html"><i class="fas fa-cog"></i> Settings</a></li>
                </ul>
            </nav>
        </aside>
        
        <!-- Main Content -->
        <main class="main-content">
            <!-- Tasks Header -->
            <div class="tasks-header fade-in-up">
                <div>
                    <h1>Tasks & Habits</h1>
                    <p>Manage your daily tasks and track your habits</p>
                </div>
                
                <div class="header-actions">
                    <button class="btn btn-outline" onclick="logout()">
                        <i class="fas fa-sign-out-alt"></i>
                        Sign Out
                    </button>
                    <div class="user-menu">
                        <div class="user-avatar" id="userAvatar"></div>
                        <span id="userName"></span>
                        <i class="fas fa-chevron-down"></i>
                    </div>
                </div>
            </div>
            
            <!-- Tasks Container -->
            <div class="tasks-container">
                <!-- Today's Tasks -->
                <div class="tasks-section fade-in-up">
                    <div class="tasks-section-header">
                        <h3 class="tasks-section-title">Today's Tasks</h3>
                        <span class="tasks-count">5 tasks</span>
                    </div>
                    <div class="tasks-list" id="todayTasks">
                        <div class="task-item" data-task-key="physics">
                            <div class="task-checkbox"></div>
                            <div class="task-content">
                                <div class="task-title">Complete Physics Study Session</div>
                                <div class="task-description">45 minutes of focused physics study</div>
                            </div>
                            <div class="task-actions">
                                <button class="task-action-btn" type="button" data-action="done">Done</button>
                                <button class="task-action-btn is-negative" type="button" data-action="not_done">Not Done</button>
                            </div>
                        </div>
                        <div class="task-item" data-task-key="exercise">
                            <div class="task-checkbox"></div>
                            <div class="task-content">
                                <div class="task-title">Morning Exercise</div>
                                <div class="task-description">50 pushups + 50 situps OR 2km run</div>
                            </div>
                            <div class="task-actions">
                                <button class="task-action-btn" type="button" data-action="done">Done</button>
                                <button class="task-action-btn is-negative" type="button" data-action="not_done">Not Done</button>
                            </div>
                        </div>
                        <div class="task-item" data-task-key="wake_up">
                            <div class="task-checkbox"></div>
                            <div class="task-content">
                                <div class="task-title">Wake Up Before 6:00 AM</div>
                                <div class="task-description">Early morning wake up routine</div>
                            </div>
                            <div class="task-actions">
                                <button class="task-action-btn" type="button" data-action="done">Done</button>
                                <button class="task-action-btn is-negative" type="button" data-action="not_done">Not Done</button>
                            </div>
                        </div>
                        <div class="task-item" data-task-key="screen_control">
                            <div class="task-checkbox"></div>
                            <div class="task-content">
                                <div class="task-title">Screen Time Control</div>
                                <div class="task-description">Less than 1 hour wasteful screen time</div>
                            </div>
                            <div class="task-actions">
                                <button class="task-action-btn" type="button" data-action="done">Done</button>
                                <button class="task-action-btn is-negative" type="button" data-action="not_done">Not Done</button>
                            </div>
                        </div>
                        <div class="task-item" data-task-key="additional_subject_chemistrymaths">
                            <div class="task-checkbox"></div>
                            <div class="task-content">
                                <div class="task-title">Additional Subject Study</div>
                                <div class="task-description">Chemistry or Maths for 45 minutes</div>
                            </div>
                            <div class="task-actions">
                                <button class="task-action-btn" type="button" data-action="done">Done</button>
                                <button class="task-action-btn is-negative" type="button" data-action="not_done">Not Done</button>
                            </div>
                        </div>
                    </div>
                </div>

                <div class="submit-bar fade-in-up">
                    <div class="submit-status" id="submitStatus">Select Done / Not Done for each task, then submit.</div>
                    <button class="submit-btn" id="submitBtn" type="button">
                        <i class="fas fa-paper-plane"></i>
                        Submit Today
                    </button>
                </div>
            </div>
        </main>
    </div>
    
    <!-- Theme Selector -->
    <div class="theme-selector">
        <button class="theme-toggle" onclick="toggleTheme()">
            <i class="fas fa-moon" id="themeIcon"></i>
        </button>
    </div>
    
    <!-- Include Footer -->
    <div id="footer-container"></div>

    <script>
        // Theme Management
        function initTheme() {
            const savedTheme = localStorage.getItem('theme') || 'light';
            document.documentElement.setAttribute('data-theme', savedTheme);
            updateThemeIcon(savedTheme);
        }
        
        function toggleTheme() {
            const currentTheme = document.documentElement.getAttribute('data-theme');
            const newTheme = currentTheme === 'light' ? 'dark' : 'light';
            
            document.documentElement.setAttribute('data-theme', newTheme);
            localStorage.setItem('theme', newTheme);
            updateThemeIcon(newTheme);
        }
        
        function updateThemeIcon(theme) {
            const icon = document.getElementById('themeIcon');
            if (icon) {
                icon.className = theme === 'light' ? 'fas fa-moon' : 'fas fa-sun';
            }
        }
        
        // Initialize theme
        initTheme();

        function getTodayISO() {
            return new Date().toISOString().split('T')[0];
        }

        function setTaskState(taskEl, state) {
            const checkbox = taskEl.querySelector('.task-checkbox');
            const doneBtn = taskEl.querySelector('[data-action="done"]');
            const notDoneBtn = taskEl.querySelector('[data-action="not_done"]');

            doneBtn.classList.toggle('is-active', state === true);
            notDoneBtn.classList.toggle('is-active', state === false);
            notDoneBtn.classList.toggle('is-negative', true);

            checkbox.classList.toggle('checked', state === true);
            taskEl.classList.toggle('completed', state === true);

            taskEl.dataset.state = state === true ? 'done' : state === false ? 'not_done' : '';
        }

        function getSelectedState(taskEl) {
            if (taskEl.dataset.state === 'done') return true;
            if (taskEl.dataset.state === 'not_done') return false;
            return null;
        }

        function updateTaskCounts() {
            const tasks = document.querySelectorAll('#todayTasks .task-item');
            const doneCount = Array.from(tasks).filter(t => getSelectedState(t) === true).length;
            const todayCount = document.querySelector('#todayTasks').parentElement.querySelector('.tasks-count');
            if (todayCount) {
                todayCount.textContent = `${doneCount}/${tasks.length} done`;
            }
        }

        function setUIReadOnly(reasonText) {
            const submitBtn = document.getElementById('submitBtn');
            const status = document.getElementById('submitStatus');
            if (status) status.textContent = reasonText;
            if (submitBtn) submitBtn.disabled = true;

            const buttons = document.querySelectorAll('#todayTasks .task-action-btn');
            buttons.forEach(btn => {
                btn.disabled = true;
            });
        }

        function initializeTaskButtons() {
            const tasks = document.querySelectorAll('#todayTasks .task-item');
            tasks.forEach(taskEl => {
                const doneBtn = taskEl.querySelector('[data-action="done"]');
                const notDoneBtn = taskEl.querySelector('[data-action="not_done"]');

                doneBtn.addEventListener('click', (e) => {
                    e.preventDefault();
                    setTaskState(taskEl, true);
                    updateTaskCounts();
                });

                notDoneBtn.addEventListener('click', (e) => {
                    e.preventDefault();
                    setTaskState(taskEl, false);
                    updateTaskCounts();
                });
            });
        }
        
        // User Management
        function updateUserInfo(user) {
            if (!user) return;
            
            // Update user avatar
            const userAvatar = document.getElementById('userAvatar');
            if (userAvatar) {
                if (user.picture) {
                    userAvatar.innerHTML = '<img src="' + user.picture + '" style="width: 100%; height: 100%; border-radius: 50%; object-fit: cover;">';
                } else {
                    userAvatar.textContent = user.name.split(' ').map(n => n[0]).join('').toUpperCase();
                }
            }
            
            // Update user name
            const userName = document.getElementById('userName');
            if (userName) {
                userName.textContent = user.name;
            }
        }
        
        function logout() {
            localStorage.removeItem('googleUser');
            window.location.href = 'signup-pro.html';
        }
        
        // Initialize Tasks
        document.addEventListener('DOMContentLoaded', function() {
            const userStr = localStorage.getItem('googleUser');
            if (!userStr) {
                window.location.href = 'signup-pro.html';
                return;
            }

            const user = JSON.parse(userStr);
            updateUserInfo(user);

            const db = new window.LocalStorageDatabase();
            const today = getTodayISO();
            const existing = (db.getDailyRecords(today, today) || []).find(r => r.userId === user.id && r.date === today);

            initializeTaskButtons();
            updateTaskCounts();

            if (existing && existing.tasksSubmitted) {
                // Load submitted state into UI
                const tasks = document.querySelectorAll('#todayTasks .task-item');
                tasks.forEach(taskEl => {
                    const key = taskEl.dataset.taskKey;
                    if (typeof existing[key] === 'boolean') {
                        setTaskState(taskEl, existing[key]);
                    }
                });

                updateTaskCounts();
                setUIReadOnly('You already submitted tasks today. Come back tomorrow.');
            }

            const submitBtn = document.getElementById('submitBtn');
            submitBtn.addEventListener('click', () => {
                const todayAgain = getTodayISO();
                const already = (db.getDailyRecords(todayAgain, todayAgain) || []).find(r => r.userId === user.id && r.date === todayAgain);
                if (already && already.tasksSubmitted) {
                    setUIReadOnly('You already submitted tasks today. Come back tomorrow.');
                    return;
                }

                const tasks = document.querySelectorAll('#todayTasks .task-item');
                const payload = {};
                let completedCount = 0;
                let hasUnselected = false;

                tasks.forEach(taskEl => {
                    const key = taskEl.dataset.taskKey;
                    const state = getSelectedState(taskEl);
                    if (state === null) {
                        hasUnselected = true;
                    }
                    payload[key] = state === true;
                    if (state === true) completedCount++;
                });

                if (hasUnselected) {
                    const status = document.getElementById('submitStatus');
                    status.textContent = 'Please select Done / Not Done for all 5 tasks before submitting.';
                    return;
                }

                const total = tasks.length;
                const productivity = Math.round((completedCount / total) * 100);
                const valid_day = completedCount === total;

                const recordData = {
                    tasksSubmitted: true,
                    tasksCompleted: completedCount,
                    tasksTotal: total,
                    productivity,
                    valid_day,
                    ...payload
                };

                if (already) {
                    db.updateDailyRecord(already.id, {
                        userId: user.id,
                        date: todayAgain,
                        ...recordData
                    });
                } else {
                    db.createDailyRecord({
                        userId: user.id,
                        date: todayAgain,
                        ...recordData
                    });
                }

                if (window.userDataManager) {
                    window.userDataManager.setCurrentUserFromLocalStorage();
                }

                const status = document.getElementById('submitStatus');
                if (status) {
                    status.textContent = 'Submitted successfully. You already submitted tasks today.';
                }

                setUIReadOnly('You already submitted tasks today. Come back tomorrow.');
            });
            
            // Add fade-in animation to elements
            const elements = document.querySelectorAll('.fade-in-up');
            elements.forEach((el, index) => {
                el.style.animationDelay = `${index * 0.1}s`;
            });
        });
        
        // Load Navigation Components
        async function loadNavigation() {
            try {
                const response = await fetch('components/navigation.html');
                const html = await response.text();
                
                const parts = html.split('<!-- Footer -->');
                const footerHtml = '<!-- Footer -->' + parts[1];
                
                const footerContainer = document.getElementById('footer-container');
                if (footerContainer) footerContainer.innerHTML = footerHtml;
                
            } catch (error) {
                console.error('Failed to load navigation:', error);
            }
        }
        
        // Load navigation when DOM is ready
        document.addEventListener('DOMContentLoaded', loadNavigation);
    </script>
</body>
</html>
```

## File: vercel.json
```json
{
  "version": 2,
  "name": "growth-tracker-pro",
  "builds": [
    {
      "src": "**/*.html",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.css",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.js",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.json",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.svg",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.ico",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.jpg",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.png",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.gif",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.woff",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.woff2",
      "use": "@vercel/static"
    },
    {
      "src": "**/*.ttf",
      "use": "@vercel/static"
    }
  ],
  "rewrites": [
    {
      "source": "/",
      "destination": "/signup-pro.html"
    },
    {
      "source": "/index.html",
      "destination": "/signup-pro.html"
    }
  ],
  "headers": [
    {
      "source": "/(.*)",
      "headers": [
        {
          "key": "X-Content-Type-Options",
          "value": "nosniff"
        },
        {
          "key": "X-Frame-Options",
          "value": "DENY"
        },
        {
          "key": "X-XSS-Protection",
          "value": "1; mode=block"
        },
        {
          "key": "Referrer-Policy",
          "value": "strict-origin-when-cross-origin"
        }
      ]
    },
    {
      "source": "/css/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    },
    {
      "source": "/js/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    },
    {
      "source": "/assets/(.*)",
      "headers": [
        {
          "key": "Cache-Control",
          "value": "public, max-age=31536000, immutable"
        }
      ]
    }
  ]
}
```

## File: vscode-profile-2026-02-18-16-40-36.cpuprofile
```
{"nodes":[{"id":1,"callFrame":{"functionName":"(root)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"hitCount":0,"children":[2,3],"locationId":0},{"id":2,"callFrame":{"functionName":"(program)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"hitCount":319,"locationId":1},{"id":3,"callFrame":{"functionName":"(idle)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"hitCount":8085,"locationId":2}],"startTime":5955332996,"endTime":5964658583,"samples":[2,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,2,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3,3],"timeDeltas":[6594,1369,1037,1057,1097,1113,1079,1082,1139,1068,1085,1199,1076,1094,1102,1024,1135,1089,1092,1091,1080,1130,1061,1084,1127,1112,1036,1057,1116,1103,1092,1091,1092,1065,1083,1090,1068,1089,1081,1153,1041,1108,1120,1135,1087,1111,1042,1126,1029,1146,1090,1094,1157,1041,1106,1092,1152,1150,1097,1112,1112,1109,1112,1122,1173,1037,1166,966,1137,1121,1088,1075,1216,1138,1080,1099,1156,1075,1081,1106,1085,1061,1096,1115,1117,1072,1072,1126,1118,1080,1087,1117,1089,1145,1089,1055,1053,1107,1166,1156,1075,1178,1166,1080,1058,1038,1046,1071,1121,1146,1048,1145,1036,1213,1072,1121,1123,1100,1139,1087,1115,1046,1145,1066,1058,1064,1077,1086,1114,1080,1138,1072,1112,1095,1103,1035,1063,1059,1111,1053,1086,1110,1115,1101,1089,1124,1057,1118,1101,1177,1039,1107,1135,1082,1106,1110,1070,1072,1125,1145,1063,1142,1171,1057,1230,938,1063,1074,1061,1068,1187,1068,1145,1094,1116,1056,1220,1058,1220,1019,1086,1022,1117,1086,1100,1089,1117,1094,1217,1068,1164,1074,1103,1013,1242,1077,1054,1099,1198,1036,1093,1104,1093,1174,1134,1045,1116,1109,1073,1097,1088,1083,1096,1094,1182,1090,1088,1084,1072,1109,1112,1106,1108,1116,1086,1099,1069,1083,1105,1109,1114,1083,1089,1264,1236,1075,1155,1126,1097,1153,1194,1085,1044,1075,1126,1055,1105,1117,1118,1043,1112,1174,1070,1096,1079,1097,1058,1073,1074,1146,1179,1070,1033,1202,1083,1085,1135,1104,1100,1122,1167,1187,1041,1069,1118,1138,1106,1102,1091,1042,1147,1137,1099,1104,1132,1099,1114,1147,1137,1085,1079,1116,1104,1128,1044,1132,1189,1037,1117,1077,1080,1113,1113,1085,1087,1100,1084,1114,1095,1271,1047,1038,1195,1084,1081,1113,1258,1205,1107,1105,1096,1139,1121,1090,1094,1176,1040,1153,1112,1083,1270,970,1091,1081,1060,1065,1081,1111,1109,1098,1121,1169,1146,1045,1085,1106,1107,1131,1094,1111,1094,1114,1103,1080,1098,1248,1084,1195,1064,1144,1028,1125,1117,1128,1126,1122,1072,1095,1108,1101,1106,1120,1176,1140,1047,1088,1101,1109,1103,1145,1139,1129,1094,1097,1097,1129,1179,1110,1168,1120,1164,1145,1106,1072,1085,1056,1030,1124,1053,1125,1106,1110,1120,1102,1093,1091,1100,1106,1103,1020,1140,1072,1049,1090,1067,1083,1118,1110,1067,1088,1114,1095,1163,1114,1105,1102,1098,1163,1028,1016,1149,1134,1138,1065,1202,1168,1064,1083,1132,1101,1154,1151,1057,1104,1107,1100,1194,1210,1112,1081,1117,1120,1061,1083,1069,1010,1131,1085,1093,1119,1116,1108,1096,1165,1125,1120,1075,1110,1117,1033,1121,1043,1186,1144,1057,1178,1042,1239,1010,1080,1263,1006,1122,1093,1114,1069,1123,1098,1079,1095,1148,1137,1107,1120,1112,1085,1232,1123,1046,1143,1120,1027,1100,1075,1230,1100,1115,1207,1042,1157,1162,1058,1145,1108,1104,1090,1190,1066,1086,1131,1212,1135,1231,1082,1082,1066,1066,1110,1095,1117,1082,1105,1192,1037,1070,1098,1083,1173,1104,1126,1142,1068,1029,1179,1045,1058,1078,1103,1090,1117,1102,1077,1113,1082,1070,1135,1016,1026,1107,1099,1120,1104,1102,1085,1200,975,1136,1113,1141,1086,1140,1093,1098,1159,1052,1080,1084,1072,1084,1088,1099,1167,1099,1114,1157,1081,1141,1010,1154,1104,1135,1117,1122,1143,1093,1100,1098,1104,1130,1146,1113,1133,1034,1143,1076,1078,1027,1201,1079,1124,1040,1119,1158,1129,1023,1173,1036,1140,1136,1163,1036,1107,1095,1088,1158,1138,988,1110,1107,1174,1165,1052,1089,1064,1099,1138,1086,1117,1086,1115,1137,1276,1029,1094,1195,1024,1093,1095,1098,1119,1199,1077,1093,1126,1056,1072,1116,1120,1110,1095,1078,1217,1078,1091,1078,1127,1094,1198,1098,1110,1048,1084,1117,1143,1090,1106,1078,1132,1106,1095,1069,1105,1103,1106,1116,1101,1072,1142,1232,1230,1127,1070,1034,1070,1173,1107,1055,1052,1049,1153,1038,1105,1147,1092,1112,1191,1066,1037,1074,1089,1121,1106,1034,1126,1124,1159,984,1120,1221,1183,1082,1177,1110,1086,1104,1058,1058,1165,1151,1103,1136,1173,1032,1106,1062,1126,1061,1123,1071,1110,1035,1068,1120,1083,1099,1032,1095,1145,1145,1131,1089,1089,1093,1126,1086,1064,1067,1069,1093,1115,1144,1105,1073,1133,1190,1170,1071,1080,1112,1123,1114,1104,1137,1116,1135,1036,1124,1090,1241,1128,1099,1113,1102,1067,1115,1140,1024,1134,1074,1087,1136,1115,1081,1083,1100,1098,1152,1068,1075,1069,1076,1143,1062,1066,1080,1119,1078,1108,1114,1070,1129,1200,1027,1090,1028,1086,1114,1104,1116,1100,1061,1141,1045,1067,1102,1100,1193,1118,1088,1147,1065,1209,1024,1079,1068,1133,1086,1116,1114,1175,1057,1091,1131,1064,1066,1079,1057,1113,1106,1143,1068,1153,1232,1018,1115,1119,1088,1039,1161,1113,1117,1130,995,1085,1137,1119,1123,1137,1112,1164,1121,1149,1162,1106,1026,1157,1049,1199,1110,1065,1109,1084,1102,1125,1098,1118,1078,1155,1067,1064,1088,1115,1107,1114,1104,1105,1100,1215,1152,1157,1141,1084,1097,1107,1140,1148,1093,1108,1131,1092,1099,1118,1090,1105,1109,1105,1086,1097,1144,1157,1050,1059,1112,1190,1058,1139,1176,1151,1153,1133,1108,1155,1171,1001,1102,1089,1048,1149,1118,1122,1132,1081,1123,1162,1187,1049,1080,1130,1064,1227,1081,1116,1103,1116,1083,1048,1205,1023,1054,1105,1083,1210,1041,1086,1110,1152,1044,1119,1122,1097,1007,1089,1115,1116,1171,1039,1096,1151,1258,1033,1137,1125,1122,1139,1048,1099,1134,1163,1103,1173,1121,1153,1165,1067,1063,1093,1068,1107,1001,1139,1102,1087,1065,1096,1162,1083,1077,1164,1123,1072,1101,1113,1151,1070,1115,1042,1106,1132,1219,1014,1084,1095,1326,1070,1076,1061,1095,1117,1078,1118,1102,1050,1198,1117,1116,1086,1084,1285,1038,1112,1173,1028,1135,1028,1053,1092,1044,1125,1128,1151,1132,1122,1012,1065,1140,1096,1038,1160,1098,1091,1080,1113,1127,1112,1106,1237,1058,1122,1088,1147,1219,1043,1054,1109,1189,1042,1081,1119,1121,1203,1072,1188,1016,1101,1111,1107,1074,1139,1129,1053,1120,958,1138,1157,1127,1203,1395,952,1102,1109,1094,1204,1051,1055,1188,1032,1107,1184,1104,1086,1128,1216,1085,1040,1097,1065,1085,1030,1123,1124,1138,1136,1129,1153,1102,1126,1068,1216,1198,1011,1165,1024,1117,1062,1082,1060,1081,1133,1112,1185,1070,1182,1094,1099,1088,1102,1100,1130,1127,1056,1125,1144,1107,1099,1119,1094,1166,1028,1085,1092,1157,1076,1130,1118,1068,1057,1066,1171,1019,1081,1140,1233,970,1043,1106,1051,1104,1109,1101,1061,1155,1097,1058,1086,1234,1080,1057,1353,985,1057,1096,1175,1002,1097,1132,1106,1113,1022,1107,1078,1126,1107,1039,1063,1107,1059,1151,1093,1077,1072,1116,1215,1080,1125,1104,1152,1096,1347,1052,1107,1064,1050,1137,1013,1140,1112,1097,1068,1134,1008,1168,1134,1076,1192,1063,1108,1089,1173,1060,1130,1020,1207,1090,1152,1109,1100,1115,1127,1051,1110,1102,1077,1084,1078,1106,1123,1127,1178,1133,1125,1234,1007,1161,1028,1165,1073,1149,1089,1091,1063,1125,1106,1130,1178,1084,1114,1065,1306,991,1113,1084,1135,1143,1098,1068,1154,972,1030,1136,1267,1125,1111,1090,1053,1103,1093,1123,1093,1111,1123,1224,1082,1042,1199,1125,1136,1110,1127,1122,1139,1086,1066,1061,1112,1174,1091,1106,1124,1197,1150,1128,1100,1102,1107,1145,1137,1050,1059,1076,1118,1128,1079,1128,1129,1283,1008,1140,1091,1243,1016,1075,1074,1092,1126,1162,1082,1075,1033,1149,1125,1196,1068,1075,1070,1127,1146,1028,1129,1101,1100,1108,1072,1085,1072,1087,1118,1127,1105,1090,1100,1108,1064,1138,1161,1028,1075,1068,1065,1121,1126,1117,1226,1030,1052,1134,1145,1082,1060,1059,1163,1117,1104,1112,1110,1073,1145,1031,1193,1099,1204,1014,1111,1122,1109,1235,1020,1113,1059,1161,1121,1131,1192,1128,1199,1136,1043,1077,1046,1221,1046,1156,1167,979,1167,1148,1110,1114,1110,1168,1302,1062,1059,1128,1050,1113,1088,1089,1114,1144,1192,1131,1101,1160,1373,1096,1075,1122,1085,1072,1078,1096,1044,1244,1131,1056,1176,1069,1091,1121,1059,1138,1097,1016,1060,1059,1154,1075,1080,1141,1083,1100,1140,1034,1143,1059,1114,1098,1105,1091,1138,1138,1128,1111,1095,1124,1110,1186,1195,1147,1065,1047,1051,1081,1052,1077,1107,1144,1068,1105,1202,1108,1112,1180,1675,632,1081,1109,1106,1091,1155,1064,1120,1172,1066,1146,1180,1499,837,1148,1085,1112,1111,1136,1124,1378,1113,1160,1407,1074,1120,1142,1120,1112,1203,1080,1121,1089,1140,1076,1098,1121,1113,1080,1127,1118,1149,1040,1209,1110,1162,1111,1135,1127,1128,1062,1047,1106,1127,1131,1170,1118,1130,1114,1043,1066,1068,1105,1124,1114,1067,1102,1122,1128,1069,1136,1094,1080,1167,1067,1110,1132,1112,1057,1067,1051,1128,1032,1109,1159,1144,1126,1142,1046,1172,1068,1155,1120,1135,1139,1087,1073,1042,1149,1141,1186,1115,1092,1113,1266,1007,1089,1107,1084,1164,1096,1062,1233,932,1123,1139,1140,1060,1095,1084,1197,1118,1045,1089,1206,1040,1109,1001,1146,1078,1192,1043,1057,1235,1032,1070,1154,1006,1121,1150,1073,1125,1084,1125,1080,1088,1083,1111,1177,1097,1070,1114,1073,1072,1142,1068,1107,1148,1191,1081,1139,1136,1161,1162,1256,989,1096,1131,1185,1006,1095,1107,1143,1149,1093,1116,1140,1096,1072,1183,1205,1074,1101,1103,1167,1134,1092,1110,1127,1155,1125,1114,1258,964,1093,1063,1144,1090,1096,1049,1070,1083,1128,1066,1097,1230,1134,1110,1125,1089,1163,1130,1029,1109,1150,922,1104,1124,1152,1025,1063,1114,1177,1078,1096,1070,1075,1128,1131,1033,1141,1076,1057,1105,1026,1083,1076,1077,1115,1092,1042,1183,1023,1132,1103,1058,1042,1059,1122,1151,1095,1093,1065,1237,1171,1022,1049,1093,1075,1104,1099,1066,1185,1026,1161,1115,1166,1064,1106,1142,1151,1071,1168,1114,1262,1002,1061,1092,1103,1118,1213,1082,1233,1032,1075,1101,1065,1078,1081,1122,1061,1199,1119,974,1153,1148,1194,1116,1092,1094,1265,1028,1075,1132,1167,1074,1131,1072,1099,1137,1094,1069,1170,1132,1112,1072,1163,1017,1217,1036,1119,1023,1200,984,1123,1126,1140,1063,1215,1043,1099,1123,1098,1036,1118,1117,1088,1166,1165,1047,1142,1136,1068,1162,1092,1054,1138,1183,1004,1047,1019,1095,1067,1153,1069,1094,1137,1123,1033,1194,1126,1069,1099,1096,1110,1107,1108,1240,1093,1218,1077,1109,1141,1116,1121,1009,1109,1050,1096,1097,1066,1110,1082,1164,1098,1068,1163,1053,1148,1239,1023,1058,1089,1081,1143,1000,1068,1057,1075,1124,1110,1105,1197,1189,1251,1107,1121,1120,1088,1050,1076,1091,1170,1055,1117,1134,1114,1076,1089,1301,1194,1119,1099,1124,1048,1071,1094,1121,1119,1123,1135,1093,1120,1064,1083,1151,1102,1116,1073,1054,1098,1122,1038,1118,1166,1092,1157,1085,1133,1103,1077,1064,1084,1091,1131,1139,1093,1104,1228,1049,1135,1065,1085,1148,1125,1119,1034,1122,1060,1100,1058,1061,1084,1049,1083,1114,1122,1117,1121,1063,1154,1113,1090,1045,1118,1080,1127,1101,1125,1086,1049,1196,990,1133,1171,1128,1148,1081,1042,1077,1141,1036,1117,2560,1351,903,1112,1146,1124,1125,1152,1047,1186,1153,1086,1135,1331,1260,1453,654,1160,1125,1135,1966,470,1095,1111,1100,1106,1135,1079,1146,1154,1980,1974,331,1146,1354,1093,1392,1128,1110,1602,1622,1405,1331,2151,1458,807,1105,1108,1143,1190,1682,1487,1477,1133,1140,1196,1131,1166,1192,1178,1788,1133,1113,1088,1193,1116,1126,1111,1080,1092,1086,1157,1039,1112,1099,1087,1084,1082,1278,1230,1105,1730,802,1230,1180,1965,788,1143,1075,1086,1084,1218,903,1085,1131,1109,1066,1128,1126,1083,1111,1096,1119,1142,1113,1094,1118,1042,1105,1048,1122,1108,1073,1079,1159,1096,1079,1056,1142,1058,1137,1096,1229,1046,1137,1106,1137,1086,1158,1095,1177,1054,1095,1138,1084,1109,1069,1166,1101,1065,1142,1125,1115,1133,1137,1157,1060,1091,1145,1297,1083,1065,1094,1086,1062,1104,1103,1105,1153,1109,1125,1089,1222,1104,1138,1056,1082,1172,1092,1192,1140,1057,1040,1124,1162,1168,1129,1176,1160,1169,1077,1084,1105,1080,1110,1068,1189,1056,1122,1137,1147,1119,1118,1148,1283,1124,1106,1044,1154,1127,1096,1065,1145,1140,1158,1154,1082,1133,1122,1189,1056,1126,1112,1088,1187,1046,1104,1187,1025,1165,1130,1112,1102,1114,1194,1076,1048,1069,1087,1111,1117,1120,1107,1167,1150,1181,1144,1184,1096,1116,1295,1030,1036,1117,1153,1093,1105,1113,1124,1158,1250,1163,1062,1298,978,1133,1108,1134,1079,1091,1031,1085,1254,1070,1132,1238,1120,1152,1160,1024,1115,1107,1054,1135,1108,1116,1101,1206,1125,1129,1162,1109,1147,1100,1074,1111,1117,1118,1078,1095,1099,1153,1069,1130,1173,1134,1061,1154,1129,1104,1134,1146,1095,1089,1064,1129,1120,1066,1242,1110,1150,1125,1172,1221,1027,1098,1183,1030,1104,1090,1079,1170,1094,1200,1138,1169,1220,1126,1069,1138,1136,1108,1108,1064,1087,1076,1138,1121,1068,1086,1129,1177,1087,1062,1154,1086,1151,1008,1111,1103,1168,1152,1116,1209,1091,1155,1059,1242,1056,1054,1066,1109,1076,1079,1133,1091,1113,1184,1122,1071,1132,1131,1131,1122,1052,1218,1066,1099,1107,1124,1042,1128,1138,1123,1045,1255,1133,1089,1137,1086,1105,1115,1130,1116,1082,1143,1087,1062,1080,1102,1136,1062,1114,1098,1117,1088,1058,1084,1133,1099,1059,1248,1103,1094,1090,1130,1140,1188,1023,1144,1051,1160,1051,1073,1078,1156,1146,1093,1188,1099,1118,1119,1107,1226,1077,1091,1145,1069,1103,1261,947,1179,1141,1125,1137,1140,1046,1150,1073,1091,1090,1106,1174,1087,1100,1099,1227,1130,1189,1100,1095,1106,1134,1193,1093,1077,1061,1165,1022,1179,1011,1139,1131,1276,1003,1250,986,1259,997,1120,1083,1102,1211,1100,1020,1186,1121,1166,1132,1103,1252,1051,1120,1101,1109,1060,1091,1047,1126,1200,1100,1104,1207,1159,1103,1108,1080,1141,1064,1111,1082,1174,1184,1032,1113,1065,1122,1079,1108,1090,1173,1136,1107,1122,1074,1080,1075,1051,1086,1067,1201,1087,1110,1215,1079,1098,1149,1096,1116,1117,1116,1108,1107,1276,1128,1091,1135,1155,1152,1181,1078,1108,1091,1091,1174,1106,1103,1129,1245,1038,1239,1013,1184,1137,1122,1072,1098,1142,1123,1131,1095,1116,1111,1111,1074,1234,1148,1079,1170,1114,1086,1162,1146,1036,1054,1085,1071,1158,1111,1082,1202,1142,1048,1166,1108,1127,1126,1124,1056,1165,985,1109,1139,1139,1079,1085,1131,1086,1108,1109,1075,1075,1034,1114,1099,1130,1041,1103,1094,1117,1306,1061,1155,1153,1117,1069,1075,1141,1116,1049,1093,1187,1122,1084,1092,1119,1131,1145,1084,1079,1241,1027,1089,1090,1136,1021,1202,1093,1067,1050,1131,1116,1159,1220,1150,1015,1147,1106,1104,1184,1046,1111,1118,1115,1082,1095,1122,1145,1105,1103,1131,1165,1055,1214,1073,1097,1174,1112,1112,1103,1145,1136,1103,1213,1099,1032,1182,1106,1130,1102,1075,1091,1084,1105,1100,1085,1171,1134,1045,1233,1027,1094,1241,978,1090,1085,1073,1195,1077,1074,1154,1130,1075,1090,1209,1078,1167,1073,1155,1087,1053,1087,1130,1068,1096,1184,1127,1140,1116,1074,1092,1095,1078,1069,1104,1198,1117,1088,1081,1055,1129,1141,1235,1124,1029,1077,1157,1112,1082,1188,1044,1122,1207,1065,1062,1096,1087,1059,1116,1229,1036,1142,1085,1047,1120,1065,1102,1073,1096,1126,1073,1109,1135,1077,1079,1190,1094,1108,1063,1154,1046,1153,1037,1066,1075,1088,1085,1176,1042,1155,1114,1093,1068,1066,1154,976,1113,1022,1105,1215,1012,1115,1102,1174,1099,1041,1077,1125,1104,1078,1128,1089,1122,1126,1064,1223,1049,1156,1151,1106,1094,1081,1106,1066,1183,1071,1115,1148,1089,1121,1175,943,1212,1196,1069,1245,953,1132,1070,1091,1153,1101,1065,1063,1213,1014,1156,1137,1144,1089,1072,1086,1307,985,1105,1078,1086,1164,1103,1127,1101,1113,1131,1069,1317,1046,1045,1002,1130,1025,1092,1097,1099,1084,1105,1055,1084,1169,1098,1110,1080,1130,1098,1095,1144,1108,1121,1101,1065,1241,1107,1091,1144,1076,1197,1067,1061,1032,1079,1064,1137,1135,1101,1101,1101,1060,1077,1138,1133,1113,1109,1101,1103,1077,1089,1140,1117,1118,1024,1193,1094,1058,1164,1168,1100,1107,1076,1134,1042,1095,1103,1112,1112,1110,1225,1074,1236,1073,1168,1029,1154,1133,1188,1146,1070,1104,1112,1042,1141,1094,1263,958,1089,1117,1132,1151,1064,1111,1266,991,1132,1082,1118,1180,1079,1161,1076,1093,1192,1124,1068,1122,1109,1151,1070,1180,1089,1237,980,1090,1215,1026,1139,1105,1132,1122,1101,1048,1077,1107,1117,1106,1088,1323,1115,1118,1073,1120,1200,1079,1089,1230,1082,1085,1086,1106,1117,1110,1120,1189,1089,1105,1076,1124,1118,1192,1050,1124,1145,1084,1076,1057,1118,1108,1101,1506,1120,1082,1102,1102,1089,1105,1087,1086,1163,1121,1089,1075,1114,1082,1125,1268,1117,1118,1120,1148,1100,1148,1112,1117,1093,1121,1097,1048,1135,1235,1091,1106,1102,1179,989,1059,1069,1083,1141,1100,1113,1109,1115,1171,1282,950,1141,1144,1133,1123,1051,1163,1046,1085,1083,1087,1093,1107,1037,1107,1118,1083,1151,1101,1045,1092,1165,1112,1165,1118,1155,1052,1059,1081,1109,1161,1181,1034,1154,1085,1083,1075,1109,1079,1082,1110,1089,1114,1112,1144,1162,1168,1111,1105,1138,1083,1095,1070,1119,1161,1094,1094,1085,1056,1127,1118,1214,1079,1073,1239,1131,1047,1128,1105,1043,1077,1125,1166,1075,1108,1157,1088,1071,1189,1055,1111,1066,1103,1069,1062,1092,1098,1114,1097,1187,1139,1186,1115,1158,979,1149,1131,1071,1088,1132,1156,1074,1079,1119,1063,1105,1114,1133,1100,1156,1040,1158,992,1133,1100,1140,1119,1106,1153,1012,1088,1139,1130,1091,1131,1178,1010,1172,1073,1129,1065,1085,1112,1078,1135,1019,1190,1136,1040,1063,1094,1173,1121,1009,1134,1064,1136,1105,1068,1138,1153,1200,1036,1134,1086,1081,1140,1109,1059,1084,1097,1113,1137,1086,1093,1089,1144,1097,1130,1097,1062,1104,1084,1083,1087,1040,1102,1081,1065,1046,1137,1138,1060,1148,1070,1096,1082,1083,1252,924,1144,1070,1037,1077,1084,1045,1053,1166,1021,1485,970,1088,1068,1073,1086,1072,1109,1059,1099,1132,1075,1087,1064,1079,1071,1121,1124,1098,1100,1157,1153,1066,1095,1058,1093,1288,1012,1112,1181,1109,1064,1052,1102,1127,1037,1174,1063,1100,1206,1066,1022,1151,1104,1095,1103,1131,1066,1088,1088,1057,1097,1038,1075,1086,1133,1088,1118,1123,1112,1209,1023,1133,1146,1126,1079,1097,1104,1132,1169,1097,1100,1135,1196,1091,1088,1119,1124,1077,1148,1084,1106,1071,1128,1041,1092,1176,1058,1199,1121,1083,1096,1199,1065,1071,1151,1123,1084,1104,1149,1077,1036,1125,1126,1213,1124,1184,1082,1103,1108,1106,1106,1299,1072,1132,1033,1104,1101,1120,1085,1105,1114,1196,1014,1092,1110,1119,1052,1111,1135,1154,1176,1187,1157,1122,1083,1155,1282,1000,1110,1091,1103,1037,1090,1063,1075,1143,1131,1178,1006,1116,1049,1110,1133,1091,1060,1090,1141,1080,1057,1060,1120,1110,1088,1127,1122,1188,1104,1093,1101,1115,1094,1118,1153,1073,1120,1124,1091,1061,1127,1105,1147,1137,1014,1084,1223,1009,1082,1033,1057,1103,1142,1225,1076,1204,1072,1250,1094,1141,1083,1063,1187,1156,1030,1038,1082,1073,1168,1109,1116,1082,1305,1049,1088,1089,1099,1155,1080,1161,1020,1058,1203,1059,1116,1067,1093,1398,982,1080,1151,1047,1205,1107,968,1145,1066,1096,1086,1182,1130,1072,1296,1013,1157,1129,1035,1098,1175,1060,1050,1071,1076,1121,1069,1120,1068,1250,1061,1244,1136,1077,1203,1105,1111,1061,1060,1100,1131,1061,1055,1100,1075,1243,1120,1074,1093,1158,1000,1057,1148,1035,1069,1061,1068,1198,1058,1342,956,1054,1048,1069,1038,1186,1169,1117,1201,982,1075,1102,1167,1091,1092,1187,1047,1106,1110,1172,993,1067,1026,1138,1051,1115,1102,1100,1123,1185,991,1033,1106,1064,1184,1037,1123,1097,1054,1048,1087,1094,1163,1126,1096,1269,1034,1142,1069,1145,1044,1045,1064,1121,965,1096,1139,1049,1129,1047,1133,1103,1114,1056,1026,1091,1035,1105,1060,1151,1019,1047,1100,1067,1071,1105,1081,1056,1057,1061,1090,1098,1116,1104,1113,1128,1129,1104,1111,1077,1125,1097,1134,1163,1094,1097,1138,1084,1062,1085,1091,1183,1094,1271,1088,1169,1033,1075,1105,1146,1053,1108,1058,1232,1096,1183,1071,1117,1119,1102,1085,1074,1178,1033,1061,1082,1126,1071,1094,1079,1045,1071,1125,1182,1053,1154,1158,1153,1074,1122,1237,1028,1081,1049,1056,1087,1109,1040,1124,1079,1075,1300,1008,1132,997,1111,1106,1106,1173,1055,1256,989,1236,1139,1087,1121,1157,1148,1089,1161,1097,1094,1136,1086,1089,1016,1073,1091,1116,1122,1147,1021,1101,1119,1157,1110,1148,1177,1070,1163,1172,1055,1125,1201,1067,1131,1055,1087,1048,1090,1072,1078,1084,1039,1147,1061,1108,1130,1242,1046,1086,1045,1216,1061,1071,1135,1145,1041,1133,1073,1095,1075,1072,1156,1041,1081,1092,1198,1063,1060,1084,1111,1103,1130,1078,1062,1242,1150,1121,1098,1122,1160,1114,1092,1081,1054,1115,1058,1029,1030,1088,1143,1175,1105,1078,1142,1112,1075,1017,1135,1075,1113,1088,1082,1075,1133,1150,1124,1259,1018,1132,1146,1047,1116,1117,1092,1069,1153,1019,1084,1120,1079,1147,1125,1157,1051,1193,1044,1108,1081,1086,1095,1132,1120,1220,1028,1102,1090,1111,1113,1143,1041,1186,1132,1107,963,1111,1147,1092,1075,1118,1038,1061,1114,1110,1087,1163,1170,1061,1096,1105,1117,1159,1113,1139,1091,1083,1142,1139,1221,1185,1048,1091,1109,1096,1134,999,1075,1110,1080,1163,1077,1084,1075,1096,1087,1150,1093,1100,1103,1135,1039,1070,1054,1083,1038,1099,1111,1085,1118,1133,1182,1091,1096,1201,1099,1095,1066,1102,1104,1185,1101,1030,1126,1151,1105,1237,1128,1083,1085,1061,1071,1087,1081,1140,1152,1096,1147,1139,1238,1114,1085,1093,1130,1053,1136,1026,1128,1062,1037,1096,1092,1167,1083,1093,1122,1138,1132,1052,1103,1108,1102,1088,1105,1111,1154,1122,1079,1105,1081,1141,1164,1169,1068,1125,1139,1076,1111,1103,1092,1081,1056,1095,1245,1072,1073,1057,1141,1093,1082,1070,1054,1102,1112,1264,951,1057,1136,1154,1162,1128,1102,1084,1193,1078,1070,1116,1102,1100,1115,1103,1184,1102,1107,1116,1165,1035,1151,1032,1096,1074,1118,1071,1067,1091,1093,1098,1077,1137,1102,1193,1132,1158,1053,1143,1063,1129,1092,1110,1081,1061,1090,1111,1096,1081,1163,1073,1160,1117,1106,1025,1083,1103,1098,1066,1092,1157,1027,1256,1100,1136,1113,1151,1068,1138,1097,1081,1090,1093,1139,1286,979,1084,1118,1078,1125,1102,1080,1193,971,1093,1082,1075,1099,1075,1139,1100,1115,1026,1156,1204,1073,1113,1096,1122,1061,1124,1101,1176,1121,1115,1127,1034,1059,1180,1182,1094,1145,1087,1125,1120,1085,1113,1143,1107,1140,1086,1145,980,1251,1092,1082,1116,1110,1119,1056,1066,1081,1097,1111,1139,1043,1096,1107,1226,1025,1102,1092,1133,1154,1090,1113,1086,1166,1089,1084,1180,1068,1161,1097,1190,1198,1068,1357,966,1068,1076,1062,1158,1117,1293,1062,1056,1143,1113,1233,1063,1176,1052,1268,1053,1085,1111,1104,1119,1110,1068,1100,1049,1125,1186,1054,1084,1067,1129,1089,1121,1059,1122,1008,1057,1143,1035,1125,1111,1075,1103,1248,997,1057,1113,1143,1085,1105,1114,1151,1094,1054,1093,1077,1150,1131,1111,1076,1106,1091,1204,1066,1005,1080,1046,1063,1071,1077,1113,1135,1079,1128,1121,1032,1067,1091,1150,1120,1089,1107,1124,1129,1150,1175,1179,1093,1121,1095,1101,1097,1041,1156,1085,1098,1077,1099,1130,1094,1053,1149,1144,1049,1166,1053,1116,1138,1104,1051,1091,1121,1077,1101,1069,1066,1114,1125,1150,1080,1097,1137,1054,1060,1097,1133,1100,1121,1082,1049,1131,1126,1120,1078,1072,1091,1113,1116,1089,1137,1092,1143,1101,1045,1219,1006,1135,1146,1086,1141,1047,1110,1035,1100,1063,1062,1061,1074,1155,1048,1111,1042,1201,1101,1137,1059,1031,1134,1107,1105,1101,1102,1135,1033,1115,1188,991,1185,1058,1142,1049,1099,1131,1012,1100,1049,1143,1101,1125,1113,1128,1116,1087,1119,1089,1116,1110,1104,1075,1125,1081,1099,1109,1050,1064,1089,1130,1128,1117,1098,1108,1073,1014,1080,1073,1073,1076,1085,1091,1084,1047,1233,1084,1117,1060,1160,1044,1115,1093,1098,1046,1076,1109,1075,1077,1095,1086,1071,1183,1066,1104,1089,1106,1092,1059,1128,1069,1087,1057,1106,1050,1074,1087,1048,1122,1088,1097,1118,1054,1098,1095,1086,1110,1082,1118,1121,1061,1215,1058,1118,1143,1110,1099,1074,1081,1091,1095,1195,1129,1078,1086,1110,1143,1102,1166,1126,1071,1032,1059,1093,1079,1107,1084,1093,1103,1095,1117,1216,1149,1074,1129,1075,1097,1087,1093,1155,1051,1057,1056,1136,1103,1096,1167,1105,1136,1193,1023,1131,1084,1096,1063,1127,1110,1135,1206,1065,1090,1153,1118,1209,1099,1111,1155,1112,1077,1179,1058,1090,1083,1099,1092,1140,1143,1108,1095,1096,1124,1084,1107,1072,1147,1101,1013,1202,1010,1096,1070,1151,1115,1190,1206,1089,1100,1139,1071,1078,1089,1106,1109,1111,1103,1057,1130,1089,1133,1149,1105,1091,1087,1050,1145,1067,1095,1081,1107,1084,1117,1165,1059,1181,1027,1145,1103,1146,1116,1143,1040,1192,1026,1046,1060,1121,1162,1091,1143,1075,1318,1068,1071,1064,1113,1143,1096,1103,1257,1120,1119,1116,1086,1103,1243,1105,1139,1112,1053,1070,1082,1112,1099,1065,1052,1084,1071,1099,1117,1057,1101,1266,1118,1095,1088,1210,1109,1128,1066,1191,1136,1131,1046,1165,1078,1177,977,1169,1078,1141,1102,1107,1105,1111,1114,1092,1124,1088,1097,1057,1172,1106,1093,1069,1036,1207,1114,1102,1123,1137,1109,1114,1214,1145,1139,1114,1159,1079,1121,1176,1057,1085,1068,1080,1084,1103,1028,1103,1094,1094,1129,1106,1058,1068,1088,1082,1120,1107,1104,1104,1151,1065,1105,1204,1113,1088,1042,1121,1072,1138,1063,1066,1091,1060,1115,1033,1183,1043,1087,1103,1049,1176,1085,1043,1145,1092,1199,1090,1110,1145,1128,1092,1280,998,1179,1105,1118,1194,963,1101,1066,1016,1123,1106,1095,1079,1198,1032,1160,1134,1068,1095,1094,1129,1117,1095,1110,1130,1157,1114,1070,1113,1123,1184,1018,1116,1154,1047,1163,1059,1122,1126,1072,1122,1114,1153,1055,1112,1074,1104,1104,1139,1127,1090,1197,1027,1047,1030,1151,1006,1061,1061,1120,1197,1040,1057,1343,927,1109,1082,1077,1081,1109,1064,1100,1115,1101,1097,1054,1086,1129,1151,1128,1146,1115,1116,1146,1030,1058,1052,1074,1145,1053,1105,1056,1093,1165,1105,1083,1027,1078,1073,1169,1109,1160,1075,1123,1116,1214,1116,1101,1072,1081,1108,1106,1185,1056,1066,1065,1068,1092,1152,1115,1086,1104,1153,1100,1031,1072,1147,1139,1102,1132,1216,1129,1173,1058,1064,1129,1186,1123,1102,1121,1090,1091,1051,1078,1137,1130,1100,1115,1102,1030,1107,1045,1077,1279,1057,1113,1109,1131,1166,1083,1047,1145,1106,1090,995,1134,1047,1110,1133,1126,1083,1085,1094,1130,1093,1103,1104,1100,1117,1188,1083,1064,1127,1094,1104,1237,1040,1129,1059,1110,1054,1271,973,1055,1098,1117,1105,1152,1238,1090,1111,1171,1120,991,1062,1085,1132,1093,1114,1039,1128,1072,1136,1073,1116,1104,1221,1037,1090,1071,1058,1092,1116,1081,1135,1199,1134,1108,1083,1191,1034,1075,1148,1026,1102,1061,1125,1112,1079,1087,1110,1087,1135,1119,1128,1160,1060,1083,1095,1109,1137,1101,1069,1117,1068,1138,1127,1198,1023,1260,1041,1091,1123,1086,1049,1082,1068,1070,1160,1066,1101,1140,1255,1033,1020,1260,1001,1117,1094,1107,1065,1110,1089,1114,1048,1074,1110,1073,1082,1103,1156,1026,1145,1141,1047,1268,1115,1102,1119,1196,996,1104,1309,949,1084,1243,1053,1041,1126,1104,1122,1166,1094,1044,1036,1125,1114,1112,1159,1081,1073,1111,1066,1074,1062,1086,1104,1108,1103,1089,1116,1124,1117,1095,1081,1060,1134,1116,1097,1077,1125,1094,1092,1101,1119,1182,1177,1082,1141,1094,1118,1092,1131,1041,1128,1062,1119,1092,1171,1041,1118,1122,1093,1186,1089,1128,1130,1133,1113,1046,1139,1050,1162,1079,1065,1104,1126,1077,1234,1064,1138,1085,1097,1127,1108,1100,1179,1087,1069,1120,1115,1105,1118,1201,1064,1082,1174,1072,1082,1073,1111,1091,1110,1111,1189,1078,1173,1124,1118,1104,1141,1331,925,1062,1097,1058,1157,1080,1095,1236,1078,1180,1193,1128,1130,1042,1161,1084,1099,1145,1127,1069,1084,1048,1219,982,1120,1189,1165,1036,1058,1052,1079,1146,1090,1140,1074,1105,1161,1161,1065,1088,1165,1131,1079,1136,1054,1157,1076,1029,1073,1111,1134,1149,1062,1143,1060,1140,1293,940,1093,1096,1072,1101,1132,1104,1104,1144,1133,1055,1117,1111,1106,1137,1060,1130,1140,1034,1068,1151,1016,1141,1090,1098,1105,1105,1123,1147,1083,1123,1110,1101,1090,1104,1144,1005,1198,1122,1040,1061,1105,1084,1081,1162,1127,1105,1035,1241,921,1167,1034,1088,1107,1107,1037,1081,1094,1122,1054,1109,1120,1102,1134,1057,1095,1058,1138,1117,1039,1063,1194,1103,1075,1120,1054,1158,1095,1104,1085,1046,1061,1106,1059,1109,1066,1045,1072,1234,1089,1078,1074,1097,1087,1100,1069,1108,1102,1076,1108,1127,1039,1076,1181,1102,1138,1051,1074,1143,1183,1018,1069,1068,1087,1064,1116,1071,1069,1084,1133,1080,1177,1093,1085,1109,1073,1238,954,1100,1125,1113,1124,1065,1156,1132,1085,1102,1071,1334,1064,1285,1085,1086,1109,1178,1040,1069,1118,1096,1080,1123,1104,1057,1183,1055,1079,1078,1181,1084,1137,1115,1106,1129,1143,1090,1067,1092,1192,1075,1087,1103,1085,1064,1165,1102,1064,1068,1062,1181,1055,1176,1070,1110,1130,1092,1138,1074,1110,1031,1181,1106,1082,1084,1081,1090,1228,1008,1083,1221,1111,1082,1163,1069,1141,1067,1055,1057,1094,1100,1159,1061,1237,1145,1145,1032,1051,1092,1129,1082,1104,1167,1097,1105,1184,1090,1146,1109,1112,1118,1124,1171,1082,1116,1008,1050,1149,1098,1050,1158,1729,951,1104,1099,1066,1145,1125,1078,1079,1038,1301,1182,1124,1072,1158,1016,1164,1096,1087,1064,1152,1094,1094,1154,1084,1107,1061,1062,1096,1156,1053,1110,1056,1073,1130,1139,1049,1063,1185,1067,1096,1104,1101,1174,1117,1080,1090,1071,1103,1119,1186,1100,1096,1125,1102,1069,1073,1026,1118,1170,1140,1102,1104,1090,1169,1147,1057,1163,1084,1123,1068,1074,1081,1098,1209,1072,1207,1102,1089,1150,1109,1083,1071,1089,1154,1072,971,1099,1065,1184,1123,1063,1069,1113,1082,1193,1067,1111,1099,1151,1078,1135,1060,1097,1213,1067,1151,1049,1104,1168,1127,1061,1064,1064,1088,1098,1078,1101,1157,1195,1121,1160,1131,1130,1138,1090,1125,1084,1074,1075,1092,1146,1042,1113,1095,1176,1118,1401,1272,1030,1072,1151,1217,974,1096,1059,1112,1092,1086,1145,1147,1104,1190,1045,1136,1099,1115,1167,1034,1064,1131,1082,1173,1126,1046,1218,1130,1168,1086,1051,1092,1149,1115,1029,1083,1099,1095,1095,1088,1123,1157,1094,1215,1179,1055,1059,1070,1132,1097,1258,884,1059,1063,1091,1131,1065,1129,1079,1174,1054,1180,952,1055,1089,1020,1156,1045,1130,1082,1042,1219,1105,1084,1129,1052,1109,1112,1000,1127,1113,1133,1009,1060,1140,1047,1192,1101,1084,1057,1097,1066,1105,1150,1083,1075,1075,1106,1104,1031,1272,1295,1075,1122,1107,1036,1175,1063,1035,1117,1083,1181,1063,1151,1031,1180,1139,1073,1113,1137,1134,1088,1078,1047,1066,1132,1141,1096,1110,1063,1116,1062,1122,1179,1028,1080,1119,1203,1087,1099,1155,1093,1056,1092,1125,1104,1121,1134,1101,1096,1071,1224,1055,1103,1107,1074,1119,1110,1099,1057,1084,1108,1105,1241,1042,1188,1052,1044,1107,1042,1175,1048,1085,1060,1086,1092,1105,1109,1189,1020,1085,1162,1178,1006,1124,1087,1110,1102,1121,1031,1071,1138,1163,1101,1122,1090,1103,1116,1106,1028,1065,1078,1079,1163,1132,1089,1117,1138,1092,1082,1072,1105,1039,1128,1109,1123,1094,1080,1091,1129,1034,1085,1205,1061,1143,1113,1177,1145,1002,1057,1065,1055,1092,1091,1112,1111,1118,1169,1212,1027,1071,1103,1099,1145,1056,1105,1174,1026,1105,1106,1051,1047,1180,1080,1188,1107,1297,1019,1073,1038,1099,1143,1131,1088,1100,1067,1197,1138,1078,1172,1077,1082,1111,1086,1152,1076,1044,1133,1089,1052,1105,1101,1116,1089,1295,1031,1089,1060,1097,1092,1128,1060,1067,1140,1082,1160,964,1148,1121,1083,1098,1173,1220,1025,1158,1083,1137,1044,1095,1110,1219,1039,1106,1125,1083,1202,1010,1070,1105,1078,1140,1013,1154,1070,1118,1092,1020,1147,1121,1201,1087,1114,1292,999,1061,1066,1069,1118,1105,1117,1097,1120,1146,1155,1121,1042,1103,1062,1096,1283,984,1170,1017,1108,1116,1042,1057,1121,1142,1240,1032,1148,1231,1115,1029,1077,1088,1090,1127,1032,1081,1186,1046,1155,1193,1058,1220,1057,1396,1042,1007,1120,1070,1131,1125,1076,1093,1123,1201,1099,1178,1086,1170,1258,1036,987,1132,1085,1113,1113,1068,1112,1169,1117,1276,1114,1135,1194,1119,1098,1112,1037,1155,1082,1108,1076,1087,1130,1112,1113,1132,1126,1111,1086,1067,1073,1167,1077,1096,1081,1070,1124,1037,1088,1193,1148,1116,1120,1103,1102,1040,1053,1057,1072,1080,1125,1118,1135,1092,1287,1005,1153,1068,1173,1100,1102,1114,1060,1206,1011,1100,1127,1124,1099,1075,1067,1175,1008,1088,1092,1029,1148,1079,1047,1095,1160,1121,1114,1075,1110,1086,1081,1127,1083,1138,1120,1109,1083,1095,1088,1096,1069,1129,1146,1070,1150,1071,1206,1124,1081,1034,1067,1029,1176,1071,1073,1130,1093,1128,1126,1136,1118,1198,1091,1100,1095,1188,1096,1138,1029,1127,1069,1126,1079,1126,1121,1055,1122,1100,1071,1152,1053,1139,1147,1083,1077,1111,1064,1136,1050,1180,1089,1075,1209,1038,1074,1094,1078,1088,1133,1093,1120,1105,1213,1087,1181,1007,1242,1012,1154,1102,1053,1097,1092,1056,1145,1022,1066,1116,1086,1132,1051,1088,1100,1097,1106,1122,1068,1054,1112,1117,1049,1068,1124,1092,1130,1067,1097,1039,1058,1055,1128,1123,1096,1088,1143,1112,1057,1112,1151,1107,1111,1065,1092,1068,1116,1090,1103,1074,1090,1054,1056,1057,1143,1160,1137,1071,1130,1117,1115,1054,1062,1121,1054,1052,1100,1103,1065,1096,1124,1122,1069,1118,1034,1187,1098,1087,1110,1108,1114,1038,1031,1134,1040,1171,1096,1126,1170,1143,1090,1051,1092,1018,1178,1004,1071,1103,1147,1294,888,1130,1134,1061,1157,1023,1125,1105,1114,1113,1208,1084,1108,1148,1182,1118,1484,1151,1069,1190,1097,1090,1168,1075,1174,1003,1043,1119,1092,1148,1083,1158,1138,1132,1013,1072,1164,1057,1090,1135,1101,1040,1088,1185,1018,1109,1161,1067,1113,1064,1263,1018,1072,1050,1068,1068,1046,1055,1104,1043,1089,1095,1137,1044,1056,1236,946,1043,1091,1125,1058,1169,1051,1075,1092,1097,1205,1112,1088,1092,1171,1039,1149,1093,1086,1129,1069,1068,1065,1067,1113,1080,1110,1240,1119,1089,1324,1035,1147,1091,1121,1100,1075,1152,1044,1081,1115,1115,1085,1095,1075,1110,1106,1100,1062,1140,1004,1068,1094,1125,1058,1115,1056,1101,1086,1145,1041,1118,1036,1059,1103,1104,1123,1197,1012,1197,981,1062,1063,1248,877,1157,1077,1128,1065,1018,1138,1136,1014,1060,1058,1076,1089,1169,1051,1085,1326,1096,1041,1057,1111,1075,1127,1048,1128,1102,1093,1112,1100,1205,1120,1059,1090,1106,1093,1030,1094,1104,1119,1138,1037,1035,1181,1131,1155,1086,1109,1119,1028,1051,1087,1052,1118,1092,1116,1108,1052,1065,1119,1133,1065,1112,1045,1076,1148,1108,1089,1058,1151,1080,1104,1033,1111,1119,1158,1090,1084,1245,1030,1177,1084,1078,1090,1140,1126,1103,1089,1192,1088,1051,1072,1080,1093,1183,1068,1080,1112,1169,1205,1040,1084,1143,1123,1106,1138,1279,1111,1163,1043,1186,1097,1084,1129,1098,1059,1120,1037,1156,1128,1130,1228,1136,1027,1236,1044,1041,1081,1127,1099,1108,1157,1165,1197,1013,1203,1097,1089,1068,1145,1133,1062,1111,1086,1103,1155,1125,1102,1072,1210,1096,1103,1121,1148,1036,1137,1111,1123,1116,1086,1060,1087,1086,1211,1076,1136,1200,1039,1167,1053,1031,1151,1110,1142,1194,1022,1040,1077,1094,1077,1122,1084,1172,1054,1151,1052,1134,1031,1039,1140,1098,1099,1136,1092,1095,1117,1127,1179,1063,1107,1159,1082,1094,1101,1034,1120,1058,1076,1063,1120,1060,1172,1108,1143,1009,1072,1061,1057,1106,1047,1026,1078,1071,1076,1090,1118,1073,1086,1108,1101,1088,1079,1055,1058,1056,1059,1076,1085,1083,1077,1094,1207,1072,1097,1071,1057,1069,1081,1089,1148,1070,1088,1079,1149,1039,1068,1184,1034,1169,1103,1064,1148,1075,1092,1089,1049,1101,1104,1043,1155,1097,1132,1013,1102,1111,1095,1050,1066,1061,1057,1092,1104,1080,1079,1101,1071,1106,1176,1084,1103,1091,1100,1079,1059,1136,1076,1077,1065,1107,1131,1106,1265,1128,1144,1067,1204,1040,1103,1092,1124,1067,1076,1084,1077,1093,1083,1073,1221,1049,1069,1081,1084,1085,1084,1102,1106,1174,1067,1067,1062,1068,1084,1174,1102,1094,1181,1137,1041,1128,1022,1101,1114,1073,1077,1080,1064,1528,1146,1049,1101,1056,1049,1060,1081,1065,1093,1004,1041,1164,1016,1053,1082,1106,1078,1040,1102,1062,1060,1027,1059,1148,1051,1039,1096,1046,1052,1103,1068,1155,1046,1084,1119,1206,1049,1069,1104,1096,1033,1025,1096,1032,1116,1100,1093,1116,1048,1117,1235,1051,1108,1084,1016,1114,1047,1110,1023,1079,1110,1090,1172,1117,1031,1126,1150,1069,1126,1120,1077,993,1075,1165,1049,1081,1111,1247,1122,1068,1136,1063,1096,1124,1094,1032,1133,1081,1098,1076,1141,1133,1212,1070,1079,1133,1148,993,1092,1049,1117,1053,1098,1075,1037,1130,1143,1242,1033,1075,1288,965,1150,1097,1146,1111,1080,1076,1106,1038,1056,1150,1046,1134,1104,1291,1100,1052,1131,1079,1013,1130,1097,1089,1074,1144,1070,1216,1077,1230,1198,983,1138,1124,1023,1090,1046,1188,972,1062,1095,1089,1109,1076,1085,1395,1021,1046,1104,1092,1095,1142,1042,1077,1082,1159,1716,949,1209,1132,1168,1059,1117,1094,1151,1132,1075,1036,1127,1066,1095,1099,1085,1117,1121,1191,1122,1048,1090,1064,1124,1115,1070,1080,1160,1162,1095,1195,1184,1079,1071,1104,1154,1182,1125,1075,1105,1073,1082,1133,1060,1102,1234,1216,1126,1334,1019,1095,1126,1080,1130,1075,1039,1069,1087,1235,1044,1086,1139,1129,1048,1082,1140,987,1048,1061,1109,1093,1082,1044,1097,1157,1095,1076,1128,1047,1062,1087,1093,1073,1100,1093,1037,1120,1088,1044,1070,1078,1077,1078,1140,1058,1078,1135,1099,1079,1114,1145,1142,1047,1052,1099,1087,1105,1084,1341,975,1145,1020,1062,1117,1151,996,1085,1056,1138,985,1043,1302,1019,1150,1098,1130,1151,1121,1085,1114,1089,1058,1052,1122,1126,1137,1118,1069,1080,1179,1092,1115,1050,1115,1068,1120,1052,1076,1067,1110,1143,1107,1085,1085,1071,1150,1094,1115,1097,1060,1124,1079,1099,1015,1112,1158,1130,1181,1038,1378,1011,1120,1147,1071,1060,1080,1115,1126,1055,1217,1146,1148,1077,1058,1454,1007,1092,1073,1100,1039,1084,1080,1101,1116,1106,1135,1133,1179,1149,1075,1173,1088,1217,1033,1064,1063,1051,1156,1049,1107,1160,1152,1055,1073,1076,1106,1087,1124,1145,1170,1070,1265,967,1075,1126,1159,1069,1067,1138,1102,1055,1145,1133,1037,1097,1081,1039,1148,1107,1076,1103,1119,1118,1120,1128,1114,1098,1111,1099,1082,1232,999,1120,1118,1055,1106,1119,1146,1135,1087,1293,933,1066,1049,1130,1102,1107,1132,1084,1211,1094,1095,1150,1126,1059,1122,1108,1103,1090,1186,1108,1030,1222,971,1056,1159,1109,1166,1055,1197,1076,1074,1157,1102,1048,1173,1177,1101,1088,1088,1099,1161,1125,1107,1109,1215,1068,1013,1141,1055,1091,1147,1074,1140,1121,1135,1124,1226,1035,1116,1104,1074,1098,1110,1061,1106,1086,1122,1131,1038,1303,1142,1079,1138,1062,1096,1085,1117,1099,1152,1088,1135,1120,1104,1046,1105,1126,1120,1118,1083,1433,852,1083,1139,1109,1104,1101,1081,1130,1129,1126,1157,1122,1104,1112,1166,1101,1116,1055,1083,1117,1066,1104,1094,1180,1124,1583,768,1064,1106,1149,1147,1147,1070,1090,1084,1265,1056,1100,1147,1180,1169,1130,1123,1132,1215,1014,1176,1046,1109,1135,1118,1123,1068,1068,1145,1124,1212,1165,1070,1110,1152,1037,1092,1094,1080,1117,1158,1090,1065,1183,1188,1143,1103,1118,1288,1005,1094,1117,1056,1090,1169,1031,1078,1209,1022,1117,1061,1081,1099,1164,1072,1055,1147,1096,1114,1071,1124,1063,1160,1063,1141,1092,1101,1179,1098,1098,1069,1147,1108,1111,1097,1115,1088,1102,1214,1165,1115,1067,1182,1296,929,1100,1120,1090,1121,1082,1097,1122,1394,1512,1125,1354,1244,1040,1124,1488,1122,1113,1081,1092,1126,1119,1562,1326,1138,1185,1138,1077,1340,946,1101,1102,1089,1072,1120,1152,1097,2181,961,1041,1078,1089,1430,1015,1190,1008,1149,1085,1082,1097,1144,1196,2225,246,1197,1174,1046,1094,1092,1035,1067,1072,1073,1115,1073,1068,1125,1115,1087,1089,1117,1021,1146,1107,982,1123,1085,1111,1103,1062,1067,1113,1187,1055,1058,1117,1025,1105,1101,1138,1143,1099,1080,1099,1024,1156,1064,1098,1137,1093,1145,1137,1163,991,1077,1068,1111,1122,1072,1105,1108,1267,1025,1149,1114,1155,1074,1179,1129,1038,1145,1024,1063,1126,1044,1110,1145,1155,1136,1348,1096,1344,1051,1123,1129,1121,1029,1095,1081,1031,1150,1117,1126,1153,1111,1088,1100,1107,1051,1145,1080,1107,1104,1116,1120,1061,1158,1172,1101,1170,1149,1123,1053,1101,1029,1159,1138,1101,1116,1066,1051,1129,1127,1134,1116,1127,1285,1057,1084,1133,1079,1028,1152,1072,1073,1072,1107,1135,1119,1102,1102,1078,1104,1079,1118,1063,1086,1080,1114,1126,1096,1122,1209,1132,1136,1217,1032,1132,1185,1115,1070,1088,1150,1096,1110,1076,1118,1141,1099,1088,1222,1223,1105,1119,1076,1202,1080,1080,1060,1117,1059,1106,1150,1180,1103,1083,1062,1114,1134,1082,1084,1100,1092,1171,1068,1111,1214,1112,1142,1143,1108,1169,1061,1130,1054,1066,1118,1113,1091,1089,1384,991,1101,1202,1112,1218,1142,1125,1123,1082,1077,1116,1126,1101,1087,1325,1181,1118,1103,1114,1061,1108,1159,1111,1055,1098,1152,1107,1112,1109,1129,1124,1039,1177,1130,1096,1101,1096,1182,1088,1089,1154,1039,1032,1112,1200,1056,1143,1105,1194,1127,1076,1089,1122,1125,1060,1123,1092,1165,1077,1177,1063,1131,1103,1125,1102,1112,1080,1216,1015,1206,1088,1080,1080,1120,1122,1147,1205,1134,1148,1156,1175,1055,1093,1060,1128,1181,1011,1109,1092,1138,1114,1216,1109,1097,1115,1118,1158,1092,1125,1041,1131,1053,1124,1031,1135,1075,1108,1087,1349,1061,1097,1081,1103,1151,1068,1080,1104,1107,1258,1003,1098,1109,1047,1154,1108,1094,1101,1186,1090,1126,1131,1059,1146,1049,1096,1118,1137,1134,1121,1088,1061,1168,1046,1069,1100,1139,1076,1124,1075,1152,1156,1156,1082,1090,1120,1181,1074,1014,1144,1084,1075,1109,1080,1097,1119,1151,1180,1122,1121,1083,1095,1112,1094,1152,1171,1056,1080,1106,1032,1178,1073,1185,1091,1068,1049,1170,1046,1089,1104,1107,1123,1111,1205,1135,1146,1139,1152,1093,1074,1126,1122,1112,1081,1060,1110,1071,1086,1081,1103,1041,1144,1168,1118,1104,1189,1207,1008,1118,1140,1097,1089,1063,1085,1051,1109,1118,1104,1103,1078,1122,1060,1090,1102,1056,1085,1080,1134,1104,1092,1071,1185,1122,1092,1095,1151,1145,1070,1085,1093,1163,1072,1084,1068,1111,1097,1105,1111,1159,1107,1193,1105,1118,1060,1107,1123,1112,1111,1090,1168,1074,1222,1160,1121,1229,1044,1061,1097,1294,1015,1084,1094,1126,1101,1189,1096,1206,1082,1112,1021,1145,1105,1161,1039,1177,1054,1081,1077,1082,1053,1075,1089,1170,1075,1098,1056,1109,1010,1121,1122,1162,1117,1066,1123,1149,1203,1073,1188,1074,1132,1223,1050,1103,1094,1069,1080,1167,1087,1101,1103,1116,1052,1137,1101,1071,1148,1113,1107,1109,1169,1088,1096,1132,1123,1045,1119,1175,1148,1159,1203,1087,1108,1124,1072,1082,1095,1136,1058,1074,1078,1128,1150,1132,1115,1131,1221,1076,1157,1004,1160,1099,1026,1163,1112,1048,1137,1128,1221,1157,1098,1052,1136,1089,1130,1040,1117,1065,1085,1105,1065,1110,1057,1133,1059,1096,1187,1013,1105,1070,1143,1089,1093,1104,1081,1138,1092,1118,1171,1089,1079,1153,1083,1088,1113,1069,1067,1066,1070,1115,1075,1120,1087,1113,1098,1142,1058,1060,1064,1140,1109,1102,1108,1102,1119,1109,1178,1124,1118,1232,1128,1098,1096,1126,1066,1085,1082,1155,1093,1114,1077,1089,1137,1195,1128,1091,1164,1057,1093,1089,1086,1095,1108,1027,1083,1112,1085,1107,1085,1153,1104,1119,1124,1089,1081,1108,1035,1112,1094,1117,1092,1052,1128,1115,1112,1146,1126,1106,1129,1044,1155,1137,1002,1066,1132,1058,1104,1063,1111,1131,1100,1146,1034,1174,1074,1080,1031,1115,1146,1111,1107,1116,1274,896,1110,1173,1074,1104,1198,1047,1105,1147,1087,1170,1119,1081,1179,1041,1098,1145,1154,1086,1078,1138,1077,1110,1120,1108,1142,1102,1061,1085,1129,1037,1115,1061,1152,1096,1102,1044,1093,1079,993,1220,1023,1061,1086,1114,1095,1104,1146,1058,1131,1102,1093,1105,1114,1110,1114,1221,1049,1055,1091,1140,1171,1082,1091,1117,1095,1273,1087,1000,1091,1158,1114,1104,1155,1035,1073,1058,1074,1102,1131,1081,1128,1097,1110,1205,1083,1191,1030,1037,1167,1095,1154,1118,1129,1150,1083,1108,1111,1109,1129,1103,1158,1154,1088,1121,1090,1163,1050,1120,1162,1038,1091,1071,1040,1029,1102,1139,1107,1019,1177,1103,1155,1112,1140,1163,990,1167,1115,1089,1103,1116,1210,1053,1049,1130,1066,1117,1089,1151,1083,1150,1026,1151,1064,1091,1154,1023,1078,1159,1090,1244,1107,1100,1126,1115,1144,1163,1081,1076,1056,1064,1086,1080,1074,1116,1112,1127,1178,1085,1164,1058,1092,1105,1132,1058,1086,1085,1086,1036,1210,989,1089,1107,1097,1099,1159,1071,1108,1135,1050,1054,1051,1103,1096,1107,1061,1123,1103,1058,1133,1052,1091,1100,1022,1140,1105,1090,1098,1106,1124,1189,1122,1095,1092,1149,1138,1099,1117,1096,1097,1249,1030,1057,1080,1285,1074,1119,1173,1088,1115,1130,1095,1114,1095,1081,1141,1214,1032,1108,989,1079,1120,1152,1129,1113,1097,1167,1040,1124,1198,1042,1097,1089,1194,1167,1125,1117,1105,1098,1136,1108,1132,1243,997,1164,1099,1103,1104,1103,1075,1137,1159,1085,1073,1152,1071,1122,1114,1112,1161,1099,1047,1086,1099,1100,1136,1137,1135,1176,1168,1099,1067,1074,1104,1086,1066],"$vscode":{"rootPath":"/home/zenx/Desktop/website-growth-main","locations":[{"callFrame":{"functionName":"(root)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"locations":[]},{"callFrame":{"functionName":"(program)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"locations":[]},{"callFrame":{"functionName":"(idle)","scriptId":"0","url":"","lineNumber":-1,"columnNumber":-1},"locations":[]}]}}
```
