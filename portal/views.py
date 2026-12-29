"""
Football 4U — Views
===================
Implements all features from the Project Abstract:

    1. User Registration and Login
    2. Football Clubs and Team Information
    3. Player Profiles
    4. Leagues and Standings
    5. Match Fixtures and Results
    6. Football News and Articles
    7. Search and Favourite Teams
    8. Admin Panel
"""

from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import login
from django.contrib.auth.forms import AuthenticationForm
from django.contrib.auth.decorators import login_required, user_passes_test
from django.utils.http import url_has_allowed_host_and_scheme
from django.contrib import messages
from django.db.models import Q

from .models import Team, Player, League, Standing, Match, Favourite, News
from .forms import (RegisterForm, TeamForm, PlayerForm, MatchForm, NewsForm)


# ---------------------------------------------------------------------------
# Home — central platform overview
# ---------------------------------------------------------------------------
def home(request):
    # Preview the Premier League table on the home page (fallback: first league)
    first_league = (League.objects.filter(league_name__icontains='Premier').first()
                    or League.objects.first())
    standings_preview = []
    if first_league:
        standings_preview = sorted(
            first_league.standings.all(),
            key=lambda s: (s.points, s.goal_difference), reverse=True)[:6]
    context = {
        'featured_teams': Team.objects.all()[:4],
        'latest_results': Match.objects.filter(status='FT').order_by('-match_date')[:6],
        'upcoming_fixtures': Match.objects.filter(status='Upcoming').order_by('match_date')[:6],
        'top_news': News.objects.all()[:3],
        'standings_preview': standings_preview,
        'preview_league': first_league,
        'total_teams': Team.objects.count(),
        'total_players': Player.objects.count(),
        'total_leagues': League.objects.count(),
        'total_news': News.objects.count(),
    }
    return render(request, 'home.html', context)


# ---------------------------------------------------------------------------
# Feature 2 — Football Clubs and Team Information
# ---------------------------------------------------------------------------
def clubs(request):
    teams = Team.objects.all()
    q = request.GET.get('q', '').strip()
    league = request.GET.get('league', '').strip()
    country = request.GET.get('country', '').strip()

    if q:
        teams = teams.filter(Q(team_name__icontains=q) | Q(country__icontains=q))
    if league:
        teams = teams.filter(league=league)
    if country:
        teams = teams.filter(country=country)

    context = {
        'teams': teams,
        'leagues': Team.objects.values_list('league', flat=True).distinct().order_by('league'),
        'countries': Team.objects.values_list('country', flat=True).distinct().order_by('country'),
        'q': q, 'league_filter': league, 'country_filter': country,
    }
    return render(request, 'clubs.html', context)


def club_detail(request, pk):
    team = get_object_or_404(Team, pk=pk)
    players = team.players.all()
    is_favourite = False
    if request.user.is_authenticated:
        is_favourite = Favourite.objects.filter(user=request.user, team=team).exists()
    return render(request, 'club_detail.html', {
        'team': team, 'players': players, 'is_favourite': is_favourite,
    })


# ---------------------------------------------------------------------------
# Feature 3 — Player Profiles
# ---------------------------------------------------------------------------
def players(request):
    players_qs = Player.objects.select_related('team').all()
    q = request.GET.get('q', '').strip()
    position = request.GET.get('position', '').strip()
    team_id = request.GET.get('team', '').strip()

    if q:
        players_qs = players_qs.filter(
            Q(player_name__icontains=q) | Q(nationality__icontains=q))
    if position:
        players_qs = players_qs.filter(position=position)
    if team_id:
        players_qs = players_qs.filter(team_id=team_id)

    context = {
        'players': players_qs,
        'positions': [c[0] for c in Player.POSITION_CHOICES],
        'teams': Team.objects.all(),
        'q': q, 'position_filter': position, 'team_filter': team_id,
    }
    return render(request, 'players.html', context)


def player_detail(request, pk):
    player = get_object_or_404(Player, pk=pk)
    return render(request, 'player_detail.html', {'player': player})


# ---------------------------------------------------------------------------
# Feature 4 — Leagues and Standings
# ---------------------------------------------------------------------------
def leagues(request):
    return render(request, 'leagues.html', {'leagues': League.objects.all()})


def league_detail(request, pk):
    league = get_object_or_404(League, pk=pk)
    standings = league.standings.all()
    # Sort by points, then goal difference
    standings = sorted(standings, key=lambda s: (s.points, s.goal_difference), reverse=True)
    return render(request, 'league_detail.html', {
        'league': league, 'standings': standings,
        'total_teams': len(standings),
    })


# ---------------------------------------------------------------------------
# Feature 5 — Match Fixtures and Results
# ---------------------------------------------------------------------------
def fixtures(request):
    tab = request.GET.get('tab', 'upcoming')
    if tab == 'results':
        matches = Match.objects.filter(status='FT').order_by('-match_date')
    else:
        matches = Match.objects.filter(status='Upcoming').order_by('match_date')
    return render(request, 'fixtures.html', {'matches': matches, 'tab': tab})


# ---------------------------------------------------------------------------
# Feature 6 — Football News and Articles
# ---------------------------------------------------------------------------
def news(request):
    news_qs = News.objects.all()
    q = request.GET.get('q', '').strip()
    category = request.GET.get('category', '').strip()
    if q:
        news_qs = news_qs.filter(Q(title__icontains=q) | Q(excerpt__icontains=q))
    if category:
        news_qs = news_qs.filter(category=category)
    context = {
        'news_list': news_qs,
        'categories': News.objects.values_list('category', flat=True).distinct().order_by('category'),
        'q': q, 'category_filter': category,
    }
    return render(request, 'news.html', context)


def news_detail(request, pk):
    article = get_object_or_404(News, pk=pk)
    return render(request, 'news_detail.html', {'article': article})


# ---------------------------------------------------------------------------
# Feature 7 — Search and Favourite Teams
# ---------------------------------------------------------------------------
def search(request):
    q = request.GET.get('q', '').strip()
    teams, players, news = [], [], []
    if q:
        teams = Team.objects.filter(team_name__icontains=q)[:10]
        players = Player.objects.filter(player_name__icontains=q)[:10]
        news = News.objects.filter(title__icontains=q)[:10]
    return render(request, 'search_results.html', {
        'q': q, 'teams': teams, 'players': players, 'news': news,
    })


@login_required
def favourites(request):
    favs = Favourite.objects.filter(user=request.user).select_related('team')
    return render(request, 'favourites.html', {'favourites': favs})


@login_required
def toggle_favourite(request, pk):
    team = get_object_or_404(Team, pk=pk)
    fav, created = Favourite.objects.get_or_create(user=request.user, team=team)
    if not created:
        fav.delete()
        messages.success(request, f'{team.team_name} removed from favourites.')
    else:
        messages.success(request, f'{team.team_name} added to favourites.')
    return redirect(request.META.get('HTTP_REFERER', '/favourites/'))


# ---------------------------------------------------------------------------
# Feature 1 — User Registration (Login/Logout use Django's built-in views)
# ---------------------------------------------------------------------------
def register(request):
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, 'Account created. Welcome to Football 4U!')
            return redirect('home')
    else:
        form = RegisterForm()
    return render(request, 'registration/register.html', {'form': form})


def admin_login(request):
    """Separate Admin Login page — only staff/superuser accounts are accepted.

    Regular users must use the normal Login page. On success the admin is
    taken to the Admin Panel (or to the safe 'next' page they asked for).
    """
    next_url = request.GET.get('next') or request.POST.get('next') or ''
    if not (next_url and url_has_allowed_host_and_scheme(
            next_url, allowed_hosts={request.get_host()}, require_https=False)):
        next_url = ''

    # Already logged in as an admin -> go straight to the panel
    if request.user.is_authenticated and request.user.is_staff:
        return redirect(next_url or 'admin_dashboard')

    if request.method == 'POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user = form.get_user()
            if user.is_staff or user.is_superuser:
                login(request, user)
                messages.success(request, f'Welcome back, {user.username} (Admin).')
                return redirect(next_url or 'admin_dashboard')
            messages.error(
                request,
                'This account does not have administrator access. '
                'Administrators only — regular users, please use the normal Login page.')
    else:
        form = AuthenticationForm()
    return render(request, 'registration/admin_login.html', {'form': form})


# ---------------------------------------------------------------------------
# Feature 8 — Admin Panel (administrator only)
# ---------------------------------------------------------------------------
def admin_required(view_func):
    return user_passes_test(lambda u: u.is_staff, login_url='/admin-login/')(view_func)


@admin_required
def admin_dashboard(request):
    context = {
        'total_teams': Team.objects.count(),
        'total_players': Player.objects.count(),
        'total_matches': Match.objects.count(),
        'total_news': News.objects.count(),
        'total_users': request.user.__class__.objects.count(),
        'total_favourites': Favourite.objects.count(),
    }
    return render(request, 'admin_panel/dashboard.html', context)


@admin_required
def admin_team_list(request):
    return render(request, 'admin_panel/team_list.html', {'teams': Team.objects.all()})


@admin_required
def admin_team_add(request):
    form = TeamForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Team added successfully.')
        return redirect('admin_team_list')
    return render(request, 'admin_panel/team_form.html', {'form': form, 'action': 'Add'})


@admin_required
def admin_team_edit(request, pk):
    team = get_object_or_404(Team, pk=pk)
    form = TeamForm(request.POST or None, instance=team)
    if form.is_valid():
        form.save()
        messages.success(request, 'Team updated successfully.')
        return redirect('admin_team_list')
    return render(request, 'admin_panel/team_form.html', {'form': form, 'action': 'Edit'})


@admin_required
def admin_team_delete(request, pk):
    team = get_object_or_404(Team, pk=pk)
    team.delete()
    messages.success(request, 'Team deleted.')
    return redirect('admin_team_list')


@admin_required
def admin_player_list(request):
    return render(request, 'admin_panel/player_list.html',
                  {'players': Player.objects.select_related('team').all()})


@admin_required
def admin_player_add(request):
    form = PlayerForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Player added successfully.')
        return redirect('admin_player_list')
    return render(request, 'admin_panel/player_form.html', {'form': form, 'action': 'Add'})


@admin_required
def admin_player_edit(request, pk):
    player = get_object_or_404(Player, pk=pk)
    form = PlayerForm(request.POST or None, instance=player)
    if form.is_valid():
        form.save()
        messages.success(request, 'Player updated successfully.')
        return redirect('admin_player_list')
    return render(request, 'admin_panel/player_form.html', {'form': form, 'action': 'Edit'})


@admin_required
def admin_player_delete(request, pk):
    player = get_object_or_404(Player, pk=pk)
    player.delete()
    messages.success(request, 'Player deleted.')
    return redirect('admin_player_list')


@admin_required
def admin_match_list(request):
    return render(request, 'admin_panel/match_list.html',
                  {'matches': Match.objects.select_related('home_team', 'away_team', 'league').all()})


@admin_required
def admin_match_add(request):
    form = MatchForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'Match added successfully.')
        return redirect('admin_match_list')
    return render(request, 'admin_panel/match_form.html', {'form': form, 'action': 'Add'})


@admin_required
def admin_match_edit(request, pk):
    match = get_object_or_404(Match, pk=pk)
    form = MatchForm(request.POST or None, instance=match)
    if form.is_valid():
        form.save()
        messages.success(request, 'Match updated successfully.')
        return redirect('admin_match_list')
    return render(request, 'admin_panel/match_form.html', {'form': form, 'action': 'Edit'})


@admin_required
def admin_match_delete(request, pk):
    match = get_object_or_404(Match, pk=pk)
    match.delete()
    messages.success(request, 'Match deleted.')
    return redirect('admin_match_list')


@admin_required
def admin_news_list(request):
    return render(request, 'admin_panel/news_list.html', {'news_list': News.objects.all()})


@admin_required
def admin_news_add(request):
    form = NewsForm(request.POST or None)
    if form.is_valid():
        form.save()
        messages.success(request, 'News article published.')
        return redirect('admin_news_list')
    return render(request, 'admin_panel/news_form.html', {'form': form, 'action': 'Add'})


@admin_required
def admin_news_edit(request, pk):
    article = get_object_or_404(News, pk=pk)
    form = NewsForm(request.POST or None, instance=article)
    if form.is_valid():
        form.save()
        messages.success(request, 'News article updated.')
        return redirect('admin_news_list')
    return render(request, 'admin_panel/news_form.html', {'form': form, 'action': 'Edit'})


@admin_required
def admin_news_delete(request, pk):
    article = get_object_or_404(News, pk=pk)
    article.delete()
    messages.success(request, 'News article deleted.')
    return redirect('admin_news_list')


@admin_required
def admin_user_list(request):
    from django.contrib.auth.models import User
    return render(request, 'admin_panel/user_list.html', {'users': User.objects.all()})
