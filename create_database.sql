-- ============================================================
-- Football 4U — Database Creation Script (MySQL)
-- Run this in phpMyAdmin (XAMPP / Laragon) or MySQL CLI
-- ============================================================

CREATE DATABASE IF NOT EXISTS football4u
    CHARACTER SET utf8mb4
    COLLATE utf8mb4_unicode_ci;

USE football4u;

-- Note: All tables (portal_team, portal_player, portal_league,
-- portal_standing, portal_match, portal_favourite, portal_news,
-- plus Django's built-in auth tables) are created automatically
-- by Django when you run:  python manage.py migrate
