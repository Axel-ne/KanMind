from django.db import models
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from kanban_app.models import Board

from .permissions import IsBoardOwner
from .serializers import (
    BoardCreateSerializer,
    BoardDetailSerializer,
    BoardListSerializer,
    BoardUpdateSerializer,
)


class BoardViewSet(viewsets.ModelViewSet):
    """Provide CRUD operations for boards."""

    queryset = Board.objects.all()
    permission_classes = [IsAuthenticated, IsBoardOwner]

    def get_queryset(self):
        """Return accessible boards for list and all boards for detail actions."""
        if self.action == "list":
            return Board.objects.filter(
                models.Q(owner=self.request.user)
                | models.Q(members=self.request.user)
            ).distinct()

        return Board.objects.all()

    def get_serializer_class(self):
        """Return the serializer matching the current board action."""
        if self.action == "list":
            return BoardListSerializer

        if self.action == "retrieve":
            return BoardDetailSerializer

        if self.action == "create":
            return BoardCreateSerializer

        if self.action in ["update", "partial_update"]:
            return BoardUpdateSerializer

        return BoardListSerializer

    def perform_create(self, serializer):
        """Create a board and assign the authenticated user as owner and member."""
        board = serializer.save(owner=self.request.user)
        board.members.add(self.request.user)