from rest_framework.permissions import BasePermission


class IsBoardMember(BasePermission):
    """Check whether the authenticated user is a member of the task board."""

    def has_object_permission(self, request, view, obj):
        """Allow access when the user is a member of the task board."""
        return obj.board.members.filter(id=request.user.id).exists()


class CanDeleteTask(BasePermission):
    """Check whether the user may delete a task."""

    def has_object_permission(self, request, view, obj):
        """Allow deletion for the task creator or board owner."""
        return (
            obj.created_by == request.user
            or obj.board.owner == request.user
        )