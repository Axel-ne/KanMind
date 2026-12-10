from rest_framework import status, viewsets
from rest_framework.exceptions import PermissionDenied
from rest_framework.permissions import IsAuthenticated
from rest_framework.response import Response

from kanban_app.models import Board
from task_app.models import Task

from .permissions import CanDeleteTask, IsBoardMember
from .serializers import TaskSerializer


class TaskViewSet(viewsets.ModelViewSet):
    """Provide API endpoints for creating and managing tasks."""

    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]
    http_method_names = ["get", "post", "patch", "delete", "head", "options"]

    def get_queryset(self):
        """Return tasks filtered by the current action and user."""
        queryset = super().get_queryset()

        if self.action == "assigned_to_me":
            return queryset.filter(assignee=self.request.user)

        if self.action == "reviewing":
            return queryset.filter(reviewer=self.request.user)

        return queryset

    def get_permissions(self):
        """Return permissions required for the current task action."""
        if self.action == "destroy":
            return [IsAuthenticated(), CanDeleteTask()]

        if self.action in ["update", "partial_update"]:
            return [IsAuthenticated(), IsBoardMember()]

        return [IsAuthenticated()]

    def assigned_to_me(self, request):
        """Return all tasks assigned to the authenticated user."""
        tasks = self.get_queryset().filter(assignee=request.user)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    def reviewing(self, request):
        """Return all tasks where the authenticated user is the reviewer."""
        tasks = self.get_queryset().filter(reviewer=request.user)
        serializer = self.get_serializer(tasks, many=True)
        return Response(serializer.data)

    def perform_create(self, serializer):
        """Create a task and assign the authenticated user as creator."""
        board = serializer.validated_data["board"]

        if not board.members.filter(id=self.request.user.id).exists():
            raise PermissionDenied(
                "You must be a board member to create a task."
            )

        serializer.save(created_by=self.request.user)

    def create(self, request, *args, **kwargs):
        """Create a task after validating that the referenced board exists."""
        board_id = request.data.get("board")

        if not Board.objects.filter(id=board_id).exists():
            return Response(
                {"detail": "Board not found."},
                status=status.HTTP_404_NOT_FOUND,
            )

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)
        self.perform_create(serializer)

        return Response(
            serializer.data,
            status=status.HTTP_201_CREATED,
        )

    def update(self, request, *args, **kwargs):
        """Update a task without allowing its board to be changed."""
        task = self.get_object()

        if "board" in request.data:
            return Response(
                {"detail": "Board cannot be changed."},
                status=status.HTTP_400_BAD_REQUEST,
            )

        serializer = self.get_serializer(
            task,
            data=request.data,
            partial=True,
        )
        serializer.is_valid(raise_exception=True)
        self.perform_update(serializer)
        return Response(serializer.data)

    def destroy(self, request, *args, **kwargs):
        """Delete a task when the user has permission to do so."""
        task = self.get_object()

        task.delete()
        return Response(status=status.HTTP_204_NO_CONTENT)