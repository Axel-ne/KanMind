from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    """Represent an authenticated KanMind user."""

    username = None
    email = models.EmailField(unique=True)
    fullname = models.CharField(max_length=150)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["fullname"]

    def __str__(self):
        """Return the user's email address as a string."""
        return self.email