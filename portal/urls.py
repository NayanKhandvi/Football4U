"""
Football 4U — App URL Configuration
"""

from django.urls import path
from django.contrib.auth import views as auth_views
from . import views

urlpatterns = [
    # Home
    path('', views.home, name='home'),

    # Feature 2 — Clubs
    path('clubs/', views.clubs, name='clubs'),
    path('clubs/<int:pk>/', views.club_detail, name='club_detail'),

    # Feature 3 — Players
    path('players/', views.players, name='players'),
    path('players/<int:pk>/', views.player_detail, name='player_detail'),

    # Feature 4 — Leagues & Standings
    path('leagues/', views.leagues, name='leagues'),
    path('leagues/<int:pk>/', views.league_detail, name='league_detail'),

    # Feature 5 — Fixtures & Results
    path('fixtures/', views.fixtures, name='fixtures'),

    # Feature 6 — News
    path('news/', views.news, name='news'),
    path('news/<int:pk>/', views.news_detail, name='news_detail'),

    # Feature 7 — Search & Favourites
    path('search/', views.search, name='search'),
    path('favourites/', views.favourites, name='favourites'),
    path('favourites/toggle/<int:pk>/', views.toggle_favourite, name='toggle_favourite'),

    # Feature 1 — Registration / Login / Logout
    path('register/', views.register, name='register'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('admin-login/', views.admin_login, name='admin_login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),

    # Feature 8 — Admin Panel
    path('admin-panel/', views.admin_dashboard, name='admin_dashboard'),
    path('admin-panel/teams/', views.admin_team_list, name='admin_team_list'),
    path('admin-panel/teams/add/', views.admin_team_add, name='admin_team_add'),
    path('admin-panel/teams/<int:pk>/edit/', views.admin_team_edit, name='admin_team_edit'),
    path('admin-panel/teams/<int:pk>/delete/', views.admin_team_delete, name='admin_team_delete'),
    path('admin-panel/players/', views.admin_player_list, name='admin_player_list'),
    path('admin-panel/players/add/', views.admin_player_add, name='admin_player_add'),
    path('admin-panel/players/<int:pk>/edit/', views.admin_player_edit, name='admin_player_edit'),
    path('admin-panel/players/<int:pk>/delete/', views.admin_player_delete, name='admin_player_delete'),
    path('admin-panel/matches/', views.admin_match_list, name='admin_match_list'),
    path('admin-panel/matches/add/', views.admin_match_add, name='admin_match_add'),
    path('admin-panel/matches/<int:pk>/edit/', views.admin_match_edit, name='admin_match_edit'),
    path('admin-panel/matches/<int:pk>/delete/', views.admin_match_delete, name='admin_match_delete'),
    path('admin-panel/news/', views.admin_news_list, name='admin_news_list'),
    path('admin-panel/news/add/', views.admin_news_add, name='admin_news_add'),
    path('admin-panel/news/<int:pk>/edit/', views.admin_news_edit, name='admin_news_edit'),
    path('admin-panel/news/<int:pk>/delete/', views.admin_news_delete, name='admin_news_delete'),
    path('admin-panel/users/', views.admin_user_list, name='admin_user_list'),
]
