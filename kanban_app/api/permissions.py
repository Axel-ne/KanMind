from rest_framework.permissions import BasePermission


class IsBoardOwner(BasePermission):
    """Check whether the authenticated user may access or delete a board."""

    def has_object_permission(self, request, view, obj):
        """Allow deletion only for the owner and other actions for members."""
        if request.method == "DELETE":
            return obj.owner == request.user

        return (
            obj.owner == request.user
            or obj.members.filter(id=request.user.id).exists()
        )