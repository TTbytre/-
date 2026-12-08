from django.shortcuts import render, redirect
from django.contrib.auth import login, logout
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.decorators import login_required
from .models import Game
from .forms import GameForm, StudioForm, GenreForm


def register_view(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            return redirect('index')
    else:
        form = UserCreationForm()
    return render(request, 'games/auth.html', {'form': form, 'title': 'Register'})


def login_view(request):
    if request.method == 'POST':
        form = AuthenticationForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect('index')
    else:
        form = AuthenticationForm()
    return render(request, 'games/auth.html', {'form': form, 'title': 'Login'})


def logout_view(request):
    logout(request)
    return redirect('login')


@login_required
def index(request):
    if request.method == 'POST':
        form_type = request.POST.get('form_type')

        if form_type == 'game':
            game_form = GameForm(request.POST, request.FILES)
            if game_form.is_valid():
                game_form.save()
                return redirect('index')

        elif form_type == 'studio':
            studio_form = StudioForm(request.POST)
            if studio_form.is_valid():
                studio_form.save()
                return redirect('index')

        elif form_type == 'genre':
            genre_form = GenreForm(request.POST)
            if genre_form.is_valid():
                genre_form.save()
                return redirect('index')

    game_form = GameForm()
    studio_form = StudioForm()
    genre_form = GenreForm()
    games = Game.objects.all()

    return render(request, 'games/index.html', {
        'form': game_form,
        'studio_form': studio_form,
        'genre_form': genre_form,
        'games': games,
    })