from django.contrib import admin
from .models import Game, Team, Tournament, TournamentGame, TeamGame, TournamentTeam, Schedule

@admin.register(Game)
class GameAdmin(admin.ModelAdmin):
    list_display = ('name', 'genre')

@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):
    list_display = ('name',)

@admin.register(Tournament)
class TournamentAdmin(admin.ModelAdmin):
    list_display = ('name',)

# Registros de las tablas binarias de validación 5NF
admin.site.register(TournamentGame)
admin.site.register(TeamGame)
admin.site.register(TournamentTeam)
admin.site.register(Schedule)
