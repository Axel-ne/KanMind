from rest_framework import generics
from rest_framework.permissions import IsAuthenticated

from comment_app.models import Comment
from .permissions import IsCommentAuthor, IsTaskBoardMember
from .serializers import CommentSerializer


class CommentListCreateView(generics.ListCreateAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsTaskBoardMember]

    def get_queryset(self):
        return Comment.objects.filter(
            task_id=self.kwargs["task_id"]
        ).order_by("created_at")

    def perform_create(self, serializer):
        serializer.save(
            task_id=self.kwargs["task_id"],
            author=self.request.user,
        )


class CommentDeleteView(generics.DestroyAPIView):
    serializer_class = CommentSerializer
    permission_classes = [IsAuthenticated, IsCommentAuthor]
    queryset = Comment.objects.all()

    def perform_destroy(self, instance):
        instance.delete()