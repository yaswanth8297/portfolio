"""
WSGI config for config project.

Exposes both ``application`` (standard WSGI) and ``app`` (Vercel Python runtime).
"""

import os
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()

# Initialize writable SQLite storage in /tmp on Vercel cold starts when no external DB is set.
if os.environ.get('VERCEL') and not Path('/tmp/db.sqlite3').exists():
    from django.core.management import call_command

    call_command('migrate', '--noinput', verbosity=0)

app = application
