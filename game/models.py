from django.db import models

class Player(models.Model):
    name = models.CharField(max_length=100)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name

class GameSession(models.Model):
    RESULT_CHOICES = [
        ('X', 'X победил'),
        ('O', 'O победил'),
        ('D', 'Ничья'),
    ]
    player = models.ForeignKey(Player, on_delete=models.CASCADE, related_name='sessions')
    result = models.CharField(max_length=1, choices=RESULT_CHOICES)
    score = models.IntegerField(default=0)  
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.player.name} - {self.get_result_display()} ({self.created_at:%Y-%m-%d %H:%M})"
