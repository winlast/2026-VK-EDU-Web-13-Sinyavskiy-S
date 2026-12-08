import os

bind = os.getenv('GUNICORN_BIND', '0.0.0.0:8000')
workers = 2
