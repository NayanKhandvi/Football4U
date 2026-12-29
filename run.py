"""
Football 4U — One-click run file
================================
Press the Play button in VS Code (or run: python run.py) and the website
starts automatically:

    * database football4u is created if missing
    * migrations are applied
    * sample data is loaded on first run
    * website starts at http://127.0.0.1:8000/

Only requirement: MySQL must be running (XAMPP MySQL or Laragon).
If it is off, this file tries to start it automatically on Windows;
otherwise it will tell you to start MySQL in XAMPP and press Play again.
"""

import os
import sys

try:  # show setup progress messages immediately in the terminal
    sys.stdout.reconfigure(line_buffering=True)
except Exception:
    pass

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'football4u.settings')
os.environ['FOOTBALL4U_BOOTSTRAPPED'] = '1'

from football4u.bootstrap import run_server

if __name__ == '__main__':
    run_server()
