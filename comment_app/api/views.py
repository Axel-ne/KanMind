from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from comment_app.models import Comment
from .permissions import IsCommentAuthor, IsTaskBoardMember
from .serializers import CommentSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    """List comments for a task and create new comments."""

    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsTaskBoardMember]

    def get_queryset(self):
        """Return comments for the requested task in chronological order."""
        return Comment.objects.filter(
            task_id=self.kwargs["task_id"]
        ).order_by("created_at")

    def perform_create(self, serializer):
        """Create a comment for the task with the authenticated user as author."""
        serializer.save(
            task_id=self.kwargs["task_id"],
            author=self.request.user,
        )


class CommentDeleteView(generics.DestroyAPIView):
    """Delete a comment when the authenticated user is its author."""

    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsCommentAuthor]
    queryset = Comment.objects.all()

    def perform_destroy(self, instance):
        """Delete the specified comment."""
        instance.delete()