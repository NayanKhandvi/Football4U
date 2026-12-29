"""
Football 4U — Database Models
==============================
Implements the entities described in the Project Abstract / ERD:

    User      -> django.contrib.auth.models.User (built-in)
    Team      -> football club information
    Player    -> player profiles and team association
    League    -> competition information
    Standing  -> league table rows (points table)
    Match     -> fixture / result details
    Favourite -> teams saved by users
    News      -> news articles published by the administrator
"""

from django.db import models
from django.contrib.auth.models import User


# ---------------------------------------------------------------------------
# Team — stores football club information
# (team_id, team_name, country + other available information)
# ---------------------------------------------------------------------------
class Team(models.Model):
    team_id = models.AutoField(primary_key=True)
    team_name = models.CharField(max_length=100)
    country = models.CharField(max_length=80)
    league = models.CharField(max_length=100, blank=True)
    stadium = models.CharField(max_length=120, blank=True)
    founded = models.PositiveIntegerField(null=True, blank=True)
    coach = models.CharField(max_length=100, blank=True)
    color = models.CharField(max_length=20, default='#16a34a',
                             help_text='Club colour in hex format, e.g. #c70101')
    initials = models.CharField(max_length=5, blank=True,
                                help_text='Short badge initials, e.g. MU')
    logo = models.CharField(max_length=100, blank=True,
                            help_text='Logo file path in static folder, e.g. img/teams/ARS.png')

    class Meta:
        ordering = ['team_name']
        verbose_name = 'Team'
        verbose_name_plural = 'Teams'

    def __str__(self):
        return self.team_name

    def save(self, *args, **kwargs):
        if not self.initials and self.team_name:
            words = self.team_name.split()
            self.initials = ''.join(w[0] for w in words[:2]).upper()
        super().save(*args, **kwargs)


# ---------------------------------------------------------------------------
# Player — stores player profiles and team association
# (player_id, player_name, position + nationality, age, stats)
# ---------------------------------------------------------------------------
class Player(models.Model):
    POSITION_CHOICES = [
        ('Goalkeeper', 'Goalkeeper'),
        ('Defender', 'Defender'),
        ('Midfielder', 'Midfielder'),
        ('Forward', 'Forward'),
    ]

    player_id = models.AutoField(primary_key=True)
    player_name = models.CharField(max_length=100)
    team = models.ForeignKey(Team, on_delete=models.CASCADE,
                             related_name='players')
    position = models.CharField(max_length=50, choices=POSITION_CHOICES)
    nationality = models.CharField(max_length=80, blank=True)
    age = models.PositiveIntegerField(null=True, blank=True)
    goals = models.PositiveIntegerField(default=0)
    assists = models.PositiveIntegerField(default=0)

    class Meta:
        ordering = ['player_name']
        verbose_name = 'Player'
        verbose_name_plural = 'Players'

    def __str__(self):
        return f'{self.player_name} ({self.team})'


# ---------------------------------------------------------------------------
# League — stores competition information
# (league_id, league_name + country, season)
# ---------------------------------------------------------------------------
class League(models.Model):
    league_id = models.AutoField(primary_key=True)
    league_name = models.CharField(max_length=100)
    country = models.CharField(max_length=80, blank=True)
    season = models.CharField(max_length=20, default='2026–27')

    class Meta:
        ordering = ['league_name']
        verbose_name = 'League'
        verbose_name_plural = 'Leagues'

    def __str__(self):
        return self.league_name


# ---------------------------------------------------------------------------
# Standing — one row of a league points table
# ---------------------------------------------------------------------------
class Standing(models.Model):
    standing_id = models.AutoField(primary_key=True)
    league = models.ForeignKey(League, on_delete=models.CASCADE,
                               related_name='standings')
    team_name = models.CharField(max_length=100)
    played = models.PositiveIntegerField(default=0)
    won = models.PositiveIntegerField(default=0)
    drawn = models.PositiveIntegerField(default=0)
    lost = models.PositiveIntegerField(default=0)
    goals_for = models.PositiveIntegerField(default=0)
    goals_against = models.PositiveIntegerField(default=0)
    form = models.CharField(max_length=5, blank=True,
                            help_text='Recent form, e.g. WWDLW')

    class Meta:
        # Points are computed in Python (property), so the view sorts
        # the table by points / goal difference.
        ordering = ['league', 'team_name']
        verbose_name = 'Standing'
        verbose_name_plural = 'Standings'

    @property
    def team_obj(self):
        """Matching Team record (by name) — used to show the club logo in tables."""
        return Team.objects.filter(team_name=self.team_name).first()

    @property
    def points(self):
        return self.won * 3 + self.drawn

    @property
    def goal_difference(self):
        return self.goals_for - self.goals_against

    def __str__(self):
        return f'{self.team_name} ({self.league})'


# ---------------------------------------------------------------------------
# Match — stores fixture, participating teams, date and result details
# (match_id, match_date, home_score, away_score + home/away team FKs)
# ---------------------------------------------------------------------------
class Match(models.Model):
    STATUS_CHOICES = [
        ('Upcoming', 'Upcoming'),
        ('FT', 'Full Time'),
    ]

    match_id = models.AutoField(primary_key=True)
    home_team = models.ForeignKey(Team, on_delete=models.CASCADE,
                                  related_name='home_matches')
    away_team = models.ForeignKey(Team, on_delete=models.CASCADE,
                                  related_name='away_matches')
    league = models.ForeignKey(League, on_delete=models.SET_NULL,
                               null=True, blank=True, related_name='matches')
    match_date = models.DateTimeField()
    home_score = models.IntegerField(null=True, blank=True)
    away_score = models.IntegerField(null=True, blank=True)
    status = models.CharField(max_length=10, choices=STATUS_CHOICES,
                              default='Upcoming')

    class Meta:
        ordering = ['match_date']
        verbose_name = 'Match'
        verbose_name_plural = 'Matches'

    def __str__(self):
        return f'{self.home_team} vs {self.away_team} ({self.match_date:%d %b %Y})'


# ---------------------------------------------------------------------------
# Favourite — stores the teams selected by users
# (favourite_id, user_id, team_id)
# ---------------------------------------------------------------------------
class Favourite(models.Model):
    favourite_id = models.AutoField(primary_key=True)
    user = models.ForeignKey(User, on_delete=models.CASCADE,
                             related_name='favourites')
    team = models.ForeignKey(Team, on_delete=models.CASCADE,
                             related_name='favourited_by')

    class Meta:
        ordering = ['-favourite_id']
        unique_together = ('user', 'team')
        verbose_name = 'Favourite'
        verbose_name_plural = 'Favourites'

    def __str__(self):
        return f'{self.user.username} → {self.team}'


# ---------------------------------------------------------------------------
# News — news articles published by the administrator
# ---------------------------------------------------------------------------
class News(models.Model):
    news_id = models.AutoField(primary_key=True)
    title = models.CharField(max_length=200)
    category = models.CharField(max_length=60, default='General')
    excerpt = models.TextField(blank=True)
    body = models.TextField(blank=True)
    author = models.CharField(max_length=100, default='Football 4U Desk')
    date = models.DateField(auto_now_add=True)
    color = models.CharField(max_length=20, default='#16a34a')

    class Meta:
        ordering = ['-date']
        verbose_name = 'News Article'
        verbose_name_plural = 'News Articles'

    def __str__(self):
        return self.title
