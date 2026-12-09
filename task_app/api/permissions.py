from rest_framework.permissions import BasePermission


class IsBoardMember(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.board.members.filter(id=request.user.id).exists()


class CanDeleteTask(BasePermission):
    def has_object_permission(self, request, view, obj):
        return (
            obj.created_by == request.user
            or obj.board.owner == request.user
        )