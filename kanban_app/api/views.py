from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from kanban_app.models import Board
from .permissions import IsBoardOwner
from .serializers import BoardSerializer


class BoardViewSet(viewsets.ModelViewSet):
    """Provide CRUD operations for boards."""

    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated, IsBoardOwner]

    def get_queryset(self):
        """Return all boards so object permissions can return 403 correctly."""
        return Board.objects.all()

    def perform_create(self, serializer):
        """Create a board and assign the authenticated user as owner and member."""
        board = serializer.save(owner=self.request.user)
        board.members.add(self.request.user)