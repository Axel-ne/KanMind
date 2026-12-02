from django.conf import settings
from django.db import models


class Board(models.Model):
    title = models.CharField(max_length=100)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="boards",
    )

    class Meta:
        ordering = ["title"]

    def __str__(self):
        return self.title