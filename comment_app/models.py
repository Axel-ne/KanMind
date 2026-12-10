from django.conf import settings
from django.db import models

from task_app.models import Task


class Comment(models.Model):
    """Represent a comment belonging to a task."""

    content = models.TextField()
    task = models.ForeignKey(
        Task,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    author = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="comments",
    )
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ["created_at"]

    def __str__(self):
        """Return a string identifying the comment author."""
        return f"Comment by {self.author.email}"