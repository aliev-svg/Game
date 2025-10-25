from django.contrib import admin

# Register your models here.

from django.contrib import admin
from .models import Player, GameSession

@admin.register(Player)
class PlayerAdmin(admin.ModelAdmin):
    list_display = ('id', 'name', 'created_at')

@admin.register(GameSession)
class GameSessionAdmin(admin.ModelAdmin):
    list_display = ('id', 'player', 'result', 'score', 'created_at')
    list_filter = ('result',)
