from django.shortcuts import render, redirect
from django.http import HttpResponse
from .models import Tournament, Game, Team, Schedule, TournamentGame, TournamentTeam, TeamGame
from django.utils.dateparse import parse_datetime
from django.views.decorators.http import require_POST

@require_POST
def delete_match(request, match_id):
    match = Schedule.objects.get(id=match_id)
    match.delete()
    return HttpResponse("")
def dashboard(request):
    # Carga inicial de la página con todo el listado de partidas agendadas
    tournaments = Tournament.objects.all()
    schedules = Schedule.objects.all().order_by('-match_date')
    return render(request, 'gestion/dashboard.html', {
        'tournaments': tournaments,
        'schedules': schedules
    })
def load_games_and_teams(request):
    tournament_id = request.GET.get('tournament')
    if not tournament_id:
        return HttpResponse('<p class="text-xs text-slate-500 italic">Selecciona un torneo para cargar videojuegos y escuadras autorizadas.</p>')
    
    games = Game.objects.filter(tournamentgame__tournament_id=tournament_id)
    return render(request, 'gestion/partials/dropdowns.html', {
        'games': games,
        'tournament_id': tournament_id,
    })

def filter_teams_by_game(request):
    game_id = request.GET.get('game')
    tournament_id = request.GET.get('tournament')
    
    if not game_id or not tournament_id:
        return HttpResponse('<option value="">Selecciona juego primero</option>')
        
    # Traer equipos que cumplen la 5NF
    valid_teams = Team.objects.filter(
        tournamentteam__tournament_id=tournament_id,
        teamgame__game_id=game_id
    )
    
    options = '<option value="">-- Selecciona --</option>'
    for team in valid_teams:
        options += f'<option value="{team.id}">{team.name}</option>'
    return HttpResponse(options)
def schedule_match(request):
    if request.method == "POST":
        tournament_id = request.POST.get('tournament')
        game_id = request.POST.get('game')
        team_a_id = request.POST.get('team_a')
        team_b_id = request.POST.get('team_b')
        match_date = request.POST.get('match_date')

        try:
            match = Schedule(
                tournament_id=tournament_id,
                game_id=game_id,
                team_a_id=team_a_id,
                team_b_id=team_b_id,
                match_date=parse_datetime(match_date)
            )
            match.save() # Ejecuta el clean() del modelo con las reglas 5NF
            
            # HTMX intercepta esto y agrega la fila a la tabla sin recargar la página entera
            return render(request, 'gestion/partials/match_row.html', {'match': match})
        except Exception as e:
            # Si rompe alguna regla 5NF mandamos un error visual rojo
            error_msg = str(e).replace("[", "").replace("]", "").replace("'", "")
            return HttpResponse(f'<div class="bg-rose-500/20 text-rose-400 p-3 rounded-lg border border-rose-500/30 font-semibold mb-4 text-sm">{error_msg}</div>', status=400)

