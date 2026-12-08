from django import forms
from .models import Game, Studio, Genre


class StudioForm(forms.ModelForm):
    class Meta:
        model = Studio
        fields = ['name']


class GenreForm(forms.ModelForm):
    class Meta:
        model = Genre
        fields = ['title']


class GameForm(forms.ModelForm):
    genres = forms.ModelMultipleChoiceField(
        queryset=Genre.objects.all(),
        widget=forms.CheckboxSelectMultiple(),
        required=False
    )

    class Meta:
        model = Game
        fields = ['title', 'studio', 'genres', 'image']