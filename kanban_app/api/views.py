from django.db.models import Q
from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated

from kanban_app.models import Board
from .serializers import BoardSerializer
from .permissions import IsBoardOwner


class BoardViewSet(viewsets.ModelViewSet):
    queryset = Board.objects.all()
    serializer_class = BoardSerializer
    permission_classes = [IsAuthenticated, IsBoardOwner]

    def get_queryset(self):
        user = self.request.user
        return Board.objects.filter(
            Q(owner=user) | Q(members=user)
        ).distinct()

    def perform_create(self, serializer):
        board = serializer.save(owner=self.request.user)
        board.members.add(self.request.user)