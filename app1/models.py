from django.contrib.auth.models import User
from django.db import models


class Board(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    location = models.CharField(max_length=2)
    piece = models.CharField(max_length=1, blank=True, default='')

    class Meta:
        unique_together = ('user', 'location')
        ordering = ['user', 'location']

    def __str__(self):
        return f'{self.user.username}:{self.location}={self.piece or "-"}'
