from rest_framework.permissions import BasePermission


class IsTaskBoardMember(BasePermission):
    def has_permission(self, request, view):
        from task_app.models import Task

        return Task.objects.filter(
            id=view.kwargs["task_id"],
            board__members=request.user,
        ).exists()


class IsCommentAuthor(BasePermission):
    def has_object_permission(self, request, view, obj):
        return obj.author == request.user