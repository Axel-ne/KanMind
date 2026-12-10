from rest_framework.permissions import BasePermission


class IsTaskBoardMember(BasePermission):
    """Check whether the authenticated user belongs to the task board."""

    def has_permission(self, request, view):
        """Allow access when the user is a member of the task's board."""
        from task_app.models import Task

        return Task.objects.filter(
            id=view.kwargs["task_id"],
            board__members=request.user,
        ).exists()


class IsCommentAuthor(BasePermission):
    """Check whether the authenticated user created the comment."""

    def has_object_permission(self, request, view, obj):
        """Allow access when the user is the comment author."""
        return obj.author == request.user