"""
Football 4U — One-click startup helpers
=======================================
Used by run.py (VS Code Play button) and by manage.py (runserver),
so a fresh project runs with NO manual setup steps:

    1. Connect to MySQL (XAMPP/Laragon) and CREATE DATABASE football4u
       if it does not exist yet. If MySQL is not running, try to start
       it from the standard XAMPP/Laragon locations (Windows).
    2. Apply all migrations (creates the tables).
    3. Load the sample data (initial_data.json) if no teams exist yet.
    4. Start the development server.

After the first run, step 3 is skipped automatically because the
database already has data.
"""

import glob
import os
import subprocess
import time

import pymysql

DB_NAME = 'football4u'
DB_USER = 'root'
DB_PASSWORD = ''
DB_HOST = '127.0.0.1'
DB_PORT = 3306


def _connect():
    return pymysql.connect(
        host=DB_HOST, user=DB_USER, password=DB_PASSWORD, port=DB_PORT,
        charset='utf8mb4', connect_timeout=3,
    )


def _create_database():
    conn = _connect()
    try:
        with conn.cursor() as cur:
            cur.execute(
                f"CREATE DATABASE IF NOT EXISTS `{DB_NAME}` "
                "CHARACTER SET utf8mb4 COLLATE utf8mb4_unicode_ci"
            )
        conn.commit()
    finally:
        conn.close()


def _try_start_mysql():
    """Best-effort: start XAMPP/Laragon MySQL if it is not running (Windows)."""
    if os.name != 'nt':
        return False
    candidates = [r'C:\xampp\mysql_start.bat', r'C:\xampp\mysql\bin\mysqld.exe']
    candidates += sorted(glob.glob(r'C:\laragon\bin\mysql\*\bin\mysqld.exe'))
    for path in candidates:
        if os.path.exists(path):
            print(f'[Football 4U] MySQL is not running - starting it from {path} ...')
            try:
                subprocess.Popen([path], creationflags=0x00000008)  # DETACHED_PROCESS
                return True
            except Exception as exc:  # noqa: BLE001 - best effort only
                print(f'[Football 4U] Could not start MySQL automatically ({exc}).')
    return False


def ensure_mysql_database():
    """Make sure the `football4u` MySQL database exists."""
    if os.environ.get('FOOTBALL4U_SQLITE'):
        print('[Football 4U] SQLite mode (FOOTBALL4U_SQLITE set) - skipping MySQL.')
        return
    last_exc = None
    for attempt in range(2):
        try:
            _create_database()
            print(f'[Football 4U] Database "{DB_NAME}" is ready.')
            return
        except Exception as exc:  # noqa: BLE001 - reported below
            last_exc = exc
            if attempt == 0 and _try_start_mysql():
                for _ in range(20):  # wait up to 20s for MySQL to come up
                    time.sleep(1)
                    try:
                        _create_database()
                        print(f'[Football 4U] Database "{DB_NAME}" is ready.')
                        return
                    except Exception:  # noqa: BLE001 - retry loop
                        continue
    raise SystemExit(
        '\n[Football 4U] MySQL is not running on 127.0.0.1:3306.\n'
        'Please open XAMPP (or Laragon), click Start for MySQL, '
        'then press Play again.\n'
        f'(Connection error: {last_exc})'
    )


def ensure_database_and_data():
    """Create DB (if needed) + migrate + load sample data (if empty)."""
    ensure_mysql_database()

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'football4u.settings')
    import django
    django.setup()

    from django.core.management import call_command
    print('[Football 4U] Applying database migrations ...')
    call_command('migrate', verbosity=0, interactive=False)

    from portal.models import Team
    if Team.objects.count() == 0:
        print('[Football 4U] Loading sample data (teams, players, leagues, '
              'matches, news, admin user) ...')
        call_command('loaddata', 'initial_data.json', verbosity=1)
        print('[Football 4U] Sample data loaded. Admin login: admin / admin123')
    else:
        print('[Football 4U] Database already has data - skipping sample data.')


def run_server():
    """Full one-click startup: setup, then serve on http://127.0.0.1:8000/"""
    ensure_database_and_data()
    os.environ['FOOTBALL4U_BOOTSTRAPPED'] = '1'

    from django.core.management import call_command
    print('\n[Football 4U] Starting website at http://127.0.0.1:8000/')
    print('[Football 4U] Press Ctrl+C in this terminal to stop the server.\n')
    try:
        call_command('runserver', '0.0.0.0:8000', use_reloader=False, verbosity=1)
    except KeyboardInterrupt:
        print('\n[Football 4U] Server stopped.')
