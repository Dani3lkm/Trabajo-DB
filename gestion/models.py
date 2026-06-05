from django.db import models
from django.core.exceptions import ValidationError

class Game(models.Model):
    name = models.CharField(max_length=100, unique=True)
    genre = models.CharField(max_length=50)

    def __str__(self):
        return self.name

class Team(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

class Tournament(models.Model):
    name = models.CharField(max_length=100, unique=True)

    def __str__(self):
        return self.name

# --- TABLAS BINARIAS DE VALIDACIÓN (5NF) ---
class TournamentGame(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('tournament', 'game')

class TeamGame(models.Model):
    team = models.ForeignKey(Team, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('team', 'game')

class TournamentTeam(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    team = models.ForeignKey(Team, on_delete=models.CASCADE)

    class Meta:
        unique_together = ('tournament', 'team')

# --- LA UNIÓN TERNARIA (EL AGENDAMIENTO) ---
class Schedule(models.Model):
    tournament = models.ForeignKey(Tournament, on_delete=models.CASCADE)
    game = models.ForeignKey(Game, on_delete=models.CASCADE)
    team_a = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_as_a')
    team_b = models.ForeignKey(Team, on_delete=models.CASCADE, related_name='matches_as_b')
    match_date = models.DateTimeField()

    def clean(self):
        if self.team_a == self.team_b:
            raise ValidationError("Un equipo no puede jugar contra sí mismo.")
        
        # Validación 5NF en Backend:
        if not TournamentGame.objects.filter(tournament=self.tournament, game=self.game).exists():
            raise ValidationError(f"El juego '{self.game}' no está permitido en este torneo.")
            
        if not TeamGame.objects.filter(team=self.team_a, game=self.game).exists():
            raise ValidationError(f"El Equipo A no domina o no juega '{self.game}'.")
            
        if not TeamGame.objects.filter(team=self.team_b, game=self.game).exists():
            raise ValidationError(f"El Equipo B no domina o no juega '{self.game}'.")
            
        if not TournamentTeam.objects.filter(tournament=self.tournament, team=self.team_a).exists():
            raise ValidationError(f"El Equipo A no está inscrito en este torneo.")
            
        if not TournamentTeam.objects.filter(tournament=self.tournament, team=self.team_b).exists():
            raise ValidationError(f"El Equipo B no está inscrito en este torneo.")

    def save(self, *args, **kwargs):
        self.full_clean()
        super().save(*args, **kwargs)

    def __str__(self):
        return f"{self.team_a} vs {self.team_b} - {self.game.name}"
