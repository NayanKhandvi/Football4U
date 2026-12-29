# ⚽ Football 4U — Football Information & Management Portal

A web-based football information portal designed for football enthusiasts. It provides a central platform to explore football clubs, players, leagues, match fixtures, results and football-related news.

| Item | Details |
|---|---|
| **Frontend** | HTML, CSS, Bootstrap |
| **Backend** | Python (Django Framework) |
| **Database** | MySQL (XAMPP / Laragon) |
| **IDE** | Visual Studio Code |

---

## ✅ Features Implemented

1. **User Registration and Login** — users can create an account and log in to access personalised features.
2. **Football Clubs and Team Information** — club name, country, real club logo, league, stadium, founded year, coach.
3. **Player Profiles** — name, team, position, nationality, age, goals and assists.
4. **Leagues and Standings** — league tables with points, goal difference and recent form.
5. **Match Fixtures and Results** — upcoming schedules and completed results.
6. **Football News and Articles** — news published by the administrator.
7. **Search and Favourite Teams** — search teams/players/news; logged-in users can save favourite teams.
8. **Admin Panel** — administrator can add, update and delete teams, players, matches and news (plus Django's built-in `/admin/`).

---

## 🗂 Project Structure

```
Football4U/
├── manage.py                  # Django project management script
├── run.py                     # One-click run file (VS Code Play button)
├── .vscode/                   # launch.json (Play button config)
├── requirements.txt           # Python dependencies
├── create_database.sql        # MySQL database creation script
├── README.md                  # This file
├── football4u/                # Project configuration package
│   ├── __init__.py
│   ├── settings.py            # Settings (MySQL database configuration)
│   ├── bootstrap.py           # Auto database/migration/seed setup for one-click run
│   ├── urls.py                # Project URL routing
│   ├── wsgi.py / asgi.py
├── portal/                    # Main application
│   ├── models.py              # Database models (Team, Player, League, Standing, Match, Favourite, News)
│   ├── views.py               # All views (user + admin panel)
│   ├── urls.py                # App URL routing
│   ├── forms.py               # Registration + admin CRUD forms
│   ├── admin.py               # Django admin registration
│   ├── fixtures/
│   │   └── initial_data.json  # Sample data (19 teams with real logos, 20 players, 6 leagues, 12 matches, 6 news)
│   ├── templatetags/
│   │   └── portal_tags.py     # Custom template filters
│   ├── templates/             # HTML templates (Bootstrap)
│   │   ├── base.html          # Base layout (navbar, footer)
│   │   ├── home.html, clubs.html, club_detail.html
│   │   ├── players.html, player_detail.html
│   │   ├── leagues.html, league_detail.html
│   │   ├── fixtures.html, news.html, news_detail.html
│   │   ├── favourites.html, search_results.html
│   │   ├── registration/      # login.html, register.html
│   │   └── admin_panel/       # dashboard + CRUD templates
│   └── static/
│       ├── css/               # bootstrap.min.css + style.css
│       ├── js/                # bootstrap.bundle.min.js + main.js
│       └── img/teams/         # Real club logo PNGs (MU.png, ARS.png, ...)
└── media/                     # Uploaded files
```

---

## 🗄 Database Design (ERD Entities)

| Entity | Main Fields |
|---|---|
| **User** (Django auth) | user_id, username, email, password |
| **Team** | team_id, team_name, country, league, stadium, founded, coach, color |
| **Player** | player_id, player_name, position, team_id (FK), nationality, age, goals, assists |
| **League** | league_id, league_name, country, season |
| **Standing** | standing_id, league_id (FK), team_name, played, won, drawn, lost, GF, GA, form |
| **Match** | match_id, home_team_id (FK), away_team_id (FK), league_id (FK), match_date, home_score, away_score, status |
| **Favourite** | favourite_id, user_id (FK), team_id (FK) |
| **News** | news_id, title, category, excerpt, body, author, date |

---

## 🚀 Run the Project — VS Code Play Button (Simple Setup)

**No manual setup steps.** Just press Play. On the first run it automatically
creates the `football4u` database in MySQL, creates all tables, loads the
sample data (19 teams with real logos, 20 players, 6 leagues with standings,
12 matches, 6 news, admin user) and starts the website.

1. **Open the project in VS Code** — unzip the project and open the
   `Football4U` folder (File → Open Folder).
2. **Press Play** — either:
   - open the **`run.py`** file and click the ▶ button at the top-right, or
   - press **Ctrl+Shift+D** (Run and Debug), select
     **Football 4U - Run Website** and click ▶ (or press F5).
3. Wait a few seconds. The terminal will show the database being created,
   migrations applied, sample data loaded (first run only) and the server
   starting.
4. **Open http://127.0.0.1:8000/** in your browser. Login with
   `admin` / `admin123`, or click Register to create your own account.
5. To stop the server, press **Ctrl+C** in the terminal (or the Stop button).

> **First-time package note:** the project needs Django 5.0.14 + PyMySQL
> (see `requirements.txt`). If pressing Play shows
> `ModuleNotFoundError: No module named 'django'`, install them once with
> `py -m pip install -r requirements.txt` and press Play again.
> Django is pinned to 5.0.14 on purpose — Django 5.1+ needs MariaDB 10.5+,
> while XAMPP ships MariaDB 10.4.

> **MySQL note:** `run.py` tries to start XAMPP/Laragon MySQL automatically
> if it is off (Windows). If the terminal says MySQL is not running, open
> XAMPP → click **Start** next to MySQL → press Play again.
> Default database settings in `football4u/settings.py`:
> NAME `football4u` · USER `root` · PASSWORD *(empty)* · HOST `127.0.0.1` · PORT `3306`.
> If your MySQL root user has a password, update `PASSWORD` there.

### Manual terminal method (alternative)

```bash
py manage.py runserver
```

This also does the automatic first-time setup (database, migrations, sample
data) and then starts the server. Other useful commands:
`py manage.py migrate` · `py manage.py loaddata initial_data.json` ·
`py manage.py check` · `py manage.py createsuperuser`

---

## 🔑 Login Credentials

| Role | Username | Password | Access |
|---|---|---|---|
| **Administrator** | `admin` | `admin123` | Full Admin Panel + Django Admin (`/admin/`) |
| **User** | Register your own account | — | Favourites, personalised features |

> You can also create your own superuser anytime with `python manage.py createsuperuser`.

---

## 📄 Page List

| URL | Page |
|---|---|
| `/` | Home (hero, latest results, fixtures, featured clubs, news) |
| `/clubs/` | Football Clubs (search + filters) |
| `/clubs/<id>/` | Club details + squad |
| `/players/` | Player Profiles (search + filters) |
| `/players/<id>/` | Player details |
| `/leagues/` | Leagues list |
| `/leagues/<id>/` | League standings table |
| `/fixtures/?tab=upcoming` | Upcoming Fixtures |
| `/fixtures/?tab=results` | Match Results |
| `/news/` | News & Articles |
| `/news/<id>/` | Full article |
| `/search/?q=...` | Global search results |
| `/favourites/` | My Favourite Teams (login required) |
| `/register/` · `/login/` · `/logout/` | User accounts |
| `/admin-login/` | Admin Login (staff/admin accounts only) |
| `/admin-panel/` | Admin Panel (staff only) |
| `/admin/` | Django built-in admin |

---

## 🔧 Useful Commands

```bash
python manage.py runserver        # Start development server
python manage.py migrate          # Apply database migrations
python manage.py loaddata initial_data.json   # Load sample data
python manage.py createsuperuser  # Create admin account
python manage.py shell            # Django shell (query the database)
python manage.py check            # Check for project errors
```
