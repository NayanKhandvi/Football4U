"""
Football 4U — Django Admin registration
=======================================
Registers all portal models in Django's built-in admin (/admin/).
"""

from django.contrib import admin
from .models import Team, Player, League, Standing, Match, Favourite, News


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('team_id', 'team_name', 'country', 'league', 'stadium', 'founded')
    search_fields = ('team_name', 'country', 'league')
    list_filter = ('country', 'league')


@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('player_id', 'player_name', 'team', 'position', 'nationality', 'goals', 'assists')
    search_fields = ('player_name', 'nationality')
    list_filter = ('position', 'team')


@admin.register(League)
class LeagueAdmin(admin.ModelAdmin):
    list_display = ('league_id', 'league_name', 'country', 'season')
    search_fields = ('league_name', 'country')


@admin.register(Standing)
class StandingAdmin(admin.ModelAdmin):
    list_display = ('standing_id', 'league', 'team_name', 'played', 'won', 'drawn', 'lost',
                    'goals_for', 'goals_against')
    search_fields = ('team_name',)
    list_filter = ('league',)


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ('match_id', 'home_team', 'away_team', 'league', 'match_date',
                    'home_score', 'away_score', 'status')
    search_fields = ('home_team__team_name', 'away_team__team_name')
    list_filter = ('status', 'league', 'match_date')


@admin.register(Favourite)
class FavouriteAdmin(admin.ModelAdmin):
    list_display = ('favourite_id', 'user', 'team')
    search_fields = ('user__username', 'team__team_name')


@admin.register(News)
class NewsAdmin(admin.ModelAdmin):
    list_display = ('news_id', 'title', 'category', 'author', 'date')
    search_fields = ('title', 'category')
    list_filter = ('category', 'date')
