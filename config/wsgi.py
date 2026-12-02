"""
WSGI config for config project.

It exposes the WSGI callable as a module-level variable named ``application``.

For more information on this file, see
https://docs.djangoproject.com/en/6.1/howto/deployment/wsgi/
"""

import os
from pathlib import Path

from django.core.wsgi import get_wsgi_application

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')

application = get_wsgi_application()
app = application


def _ensure_vercel_demo_db():
    """Initialize ephemeral SQLite demo DB on Vercel when DATABASE_URL is unset."""
    if not os.environ.get('VERCEL') or os.environ.get('DATABASE_URL'):
        return

    db_path = Path('/tmp/db.sqlite3')
    if db_path.exists():
        return

    from django.core.management import call_command

    call_command('migrate', interactive=False, verbosity=0)
    call_command('seed_doccure', verbosity=0)


_ensure_vercel_demo_db()
