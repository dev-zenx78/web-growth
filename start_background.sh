#!/bin/bash

# Growth Tracker 24/7 Background Startup Script

# Navigate to the project directory
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" >/dev/null 2>&1 && pwd )"
cd "$DIR"

# Activate virtual environment if it exists
if [ -d ".venv" ]; then
    source .venv/bin/activate
elif [ -d "venv" ]; then
    source venv/bin/activate
fi

# Install requirements just in case
pip install -r requirements.txt

# Check if port 5000 is already in use
PORT_IN_USE=$(lsof -i:5000 -t)
if [ ! -z "$PORT_IN_USE" ]; then
    echo "Port 5000 is in use (PID: $PORT_IN_USE). Killing it for restart..."
    kill -9 $PORT_IN_USE
fi

# Start the application using gunicorn in the background
# -w 4: 4 worker processes
# -b 0.0.0.0:5000: bind to all interfaces on port 5000
# --daemon: run in background
# --access-logfile: log requests
echo "Starting Growth Tracker in background..."
gunicorn -w 4 -b 0.0.0.0:5000 app:app --daemon --access-logfile ./data/access.log --error-logfile ./data/error.log

echo "Growth Tracker is now running at http://localhost:5000"
echo "Check logs in ./data/access.log and ./data/error.log"
echo "To stop the app, run: kill \$(lsof -t -i:5000)"
