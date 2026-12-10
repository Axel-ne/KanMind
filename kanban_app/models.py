from django.conf import settings
from django.db import models


class Board(models.Model):
    """Represent a KanMind board with an owner and members."""

    title = models.CharField(max_length=100)
    owner = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="boards",
    )
    members = models.ManyToManyField(
        settings.AUTH_USER_MODEL,
        related_name="member_boards",
        blank=True,
    )

    class Meta:
        ordering = ["title"]

    def __str__(self):
        """Return the board title as a string."""
        return self.title