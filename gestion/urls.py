from django.urls import path
from . import views

urlpatterns = [
    path('', views.dashboard, name='dashboard'),
    path('schedule/add/', views.schedule_match, name='schedule_match'),  # Ajustado a tu log
    path('ajax/load-games-teams/', views.load_games_and_teams, name='ajax_load_games_teams'),
    path('ajax/filter-teams-by-game/', views.filter_teams_by_game, name='ajax_filter_teams_by_game'),
    
    # ESTA ES LA QUE FALTA EN TU LOG:
    path('delete-match/<int:match_id>/', views.delete_match, name='delete_match'),
]
