from django.shortcuts import render, redirect, get_object_or_404
from .models import Player, GameSession
from .forms import PlayerForm, GameSessionForm

# === PLAYER CRUD ===
def player_list(request):
    players = Player.objects.all().order_by('-created_at')
    return render(request, 'game/player_list.html', {'players': players})

def player_create(request):
    if request.method == 'POST':
        form = PlayerForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = PlayerForm()
    return render(request, 'game/player_form.html', {'form': form, 'title': 'Добавить игрока'})

def player_update(request, pk):
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        form = PlayerForm(request.POST, instance=player)
        if form.is_valid():
            form.save()
            return redirect('player_list')
    else:
        form = PlayerForm(instance=player)
    return render(request, 'game/player_form.html', {'form': form, 'title': 'Редактировать игрока'})

def player_delete(request, pk):
    player = get_object_or_404(Player, pk=pk)
    if request.method == 'POST':
        player.delete()
        return redirect('player_list')
    return render(request, 'game/player_confirm_delete.html', {'player': player})

# === GAMESESSION CRUD ===
def session_list(request):
    sessions = GameSession.objects.select_related('player').all().order_by('-created_at')
    return render(request, 'game/session_list.html', {'sessions': sessions})

def session_create(request):
    if request.method == 'POST':
        form = GameSessionForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('session_list')
    else:
        form = GameSessionForm()
    return render(request, 'game/session_form.html', {'form': form, 'title': 'Добавить сессию'})

def session_update(request, pk):
    session = get_object_or_404(GameSession, pk=pk)
    if request.method == 'POST':
        form = GameSessionForm(request.POST, instance=session)
        if form.is_valid():
            form.save()
            return redirect('session_list')
    else:
        form = GameSessionForm(instance=session)
    return render(request, 'game/session_form.html', {'form': form, 'title': 'Редактировать сессию'})

def session_delete(request, pk):
    session = get_object_or_404(GameSession, pk=pk)
    if request.method == 'POST':
        session.delete()
        return redirect('session_list')
    return render(request, 'game/session_confirm_delete.html', {'session': session})

# === Game page (browser tic-tac-toe) ===
def play(request):
    # страница с JS-игрой; форма для сохранения результата
    players = Player.objects.all()
    return render(request, 'game/play.html', {'players': players})

from django.shortcuts import render

def play_page(request):
    return render(request, 'game/play.html')
