#!/usr/bin/env bash
# Render build command: ./build.sh
set -o errexit
pip install -r requirements.txt
python manage.py collectstatic --no-input
python manage.py migrate --no-input
python manage.py create_demo_users
python manage.py seed_events
