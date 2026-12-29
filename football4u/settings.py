"""
Django settings for Football 4U project.

Football 4U — A Football Information and Management Portal

Database : MySQL (via XAMPP / Laragon)
Backend  : Python (Django Framework)
Frontend : HTML, CSS, Bootstrap
"""

import os
from pathlib import Path

# Use PyMySQL as the MySQL driver (pure-Python, easy to install on Windows)
import pymysql
pymysql.install_as_MySQLdb()

# Build paths inside the project like this: BASE_DIR / 'subdir'.
BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'django-insecure-football4u-college-project-2026-27'

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True

ALLOWED_HOSTS = ['*']

# Application definition
INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'portal',   # Football 4U main application
]

MIDDLEWARE = [
    'django.middleware.security.SecurityMiddleware',
    'django.contrib.sessions.middleware.SessionMiddleware',
    'django.middleware.common.CommonMiddleware',
    'django.middleware.csrf.CsrfViewMiddleware',
    'django.contrib.auth.middleware.AuthenticationMiddleware',
    'django.contrib.messages.middleware.MessageMiddleware',
    'django.middleware.clickjacking.XFrameOptionsMiddleware',
]

ROOT_URLCONF = 'football4u.urls'

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [BASE_DIR / 'portal' / 'templates'],
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

WSGI_APPLICATION = 'football4u.wsgi.application'

# ---------------------------------------------------------------------------
# Database configuration — MySQL (XAMPP / Laragon)
# ---------------------------------------------------------------------------
# Before running the project:
#   1. Start MySQL in XAMPP (or Laragon).
#   2. Create the database:  CREATE DATABASE football4u CHARACTER SET utf8mb4;
#      (or run the create_database.sql file provided with this project)
#   3. If your MySQL root user has a password, update USER / PASSWORD below.
DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.mysql',
        'NAME': 'football4u',        # Database name
        'USER': 'root',              # MySQL username (XAMPP default)
        'PASSWORD': '',              # MySQL password (XAMPP default: empty)
        'HOST': '127.0.0.1',         # Database host
        'PORT': '3306',              # Database port
        'OPTIONS': {
            'charset': 'utf8mb4',
        },
    }
}

# Optional fallback (used only for testing without MySQL):
# set environment variable FOOTBALL4U_SQLITE to a .sqlite3 file path.
if os.environ.get('FOOTBALL4U_SQLITE'):
    DATABASES = {
        'default': {
            'ENGINE': 'django.db.backends.sqlite3',
            'NAME': os.environ['FOOTBALL4U_SQLITE'],
        }
    }

# Password validation
AUTH_PASSWORD_VALIDATORS = [
    {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
    {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
    {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
    {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
]

# Internationalization
LANGUAGE_CODE = 'en-us'
TIME_ZONE = 'Asia/Kolkata'
USE_I18N = True
USE_TZ = True

# Static files (CSS, JavaScript, Images)
STATIC_URL = 'static/'
STATICFILES_DIRS = [BASE_DIR / 'portal' / 'static']

# Media files (uploaded files)
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'

# Default primary key field type
DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

# Login / Logout redirects
LOGIN_URL = '/login/'
LOGIN_REDIRECT_URL = '/'
LOGOUT_REDIRECT_URL = '/'
