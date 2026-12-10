from django.contrib.auth import get_user_model
from rest_framework import serializers

from comment_app.models import Comment


User = get_user_model()


class CommentAuthorSerializer(serializers.ModelSerializer):
    """Serialize the public data of a comment author."""

    class Meta:
        model = User
        fields = ["id", "email", "fullname"]


class CommentSerializer(serializers.ModelSerializer):
    """Serialize comments for the API."""

    author = CommentAuthorSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ["id", "created_at", "author", "content"]
        read_only_fields = ["id", "created_at", "author"]