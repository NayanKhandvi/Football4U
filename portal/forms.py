"""
Football 4U — Forms
===================
User registration form and ModelForms used by the Admin Panel
to add / update / delete website records.
"""

from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm

from .models import Team, Player, Match, News


class RegisterForm(UserCreationForm):
    """User registration form (username, email, password)."""
    email = forms.EmailField(required=True)

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class TeamForm(forms.ModelForm):
    class Meta:
        model = Team
        fields = ['team_name', 'country', 'league', 'stadium',
                  'founded', 'coach', 'color', 'initials', 'logo']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class PlayerForm(forms.ModelForm):
    class Meta:
        model = Player
        fields = ['player_name', 'team', 'position', 'nationality',
                  'age', 'goals', 'assists']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class MatchForm(forms.ModelForm):
    class Meta:
        model = Match
        fields = ['home_team', 'away_team', 'league', 'match_date',
                  'home_score', 'away_score', 'status']
        widgets = {
            'match_date': forms.DateTimeInput(attrs={'type': 'datetime-local'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'category', 'excerpt', 'body', 'author', 'color']
        widgets = {
            'excerpt': forms.Textarea(attrs={'rows': 3}),
            'body': forms.Textarea(attrs={'rows': 8}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs.update({'class': 'form-control'})
