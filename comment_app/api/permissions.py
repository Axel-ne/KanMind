from rest_framework.exceptions import NotFound
from rest_framework.permissions import BasePermission


class IsTaskBoardMember(BasePermission):
    """Check whether the authenticated user belongs to the task board."""

    def has_permission(self, request, view):
        """Return 404 for a missing task and 403 for non-members."""
        from task_app.models import Task

        task = Task.objects.filter(
            id=view.kwargs["task_id"]
        ).first()

        if task is None:
            raise NotFound("Task not found.")

        return task.board.members.filter(id=request.user.id).exists()


class IsCommentAuthor(BasePermission):
    """Check whether the authenticated user created the comment."""

    def has_object_permission(self, request, view, obj):
        """Allow access when the user is the comment author."""
        return obj.author == request.user