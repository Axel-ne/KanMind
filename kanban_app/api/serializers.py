from django.contrib.auth import get_user_model
from rest_framework import serializers

from kanban_app.models import Board
from task_app.api.serializers import TaskSerializer


User = get_user_model()


class BoardMemberSerializer(serializers.ModelSerializer):
    """Serialize board members with their public user data."""

    class Meta:
        model = User
        fields = ["id", "email", "fullname"]


class BoardListSerializer(serializers.ModelSerializer):
    """Serialize boards for the board overview."""

    member_count = serializers.IntegerField(
        source="members.count",
        read_only=True,
    )
    ticket_count = serializers.IntegerField(
        source="tasks.count",
        read_only=True,
    )
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()
    owner_id = serializers.IntegerField(
        source="owner.id",
        read_only=True,
    )

    class Meta:
        model = Board
        fields = [
            "id",
            "title",
            "member_count",
            "ticket_count",
            "tasks_to_do_count",
            "tasks_high_prio_count",
            "owner_id",
        ]

    def get_tasks_to_do_count(self, obj):
        """Return the number of tasks with to-do status."""
        return obj.tasks.filter(status="to-do").count()

    def get_tasks_high_prio_count(self, obj):
        """Return the number of high-priority tasks."""
        return obj.tasks.filter(priority="high").count()


class BoardDetailSerializer(serializers.ModelSerializer):
    """Serialize a board with its members and tasks."""

    members = BoardMemberSerializer(
        many=True,
        read_only=True,
    )
    tasks = TaskSerializer(
        many=True,
        read_only=True,
    )
    owner_id = serializers.IntegerField(
        source="owner.id",
        read_only=True,
    )

    class Meta:
        model = Board
        fields = [
            "id",
            "title",
            "owner_id",
            "members",
            "tasks",
        ]


class BoardCreateSerializer(serializers.ModelSerializer):
    """Validate board creation data and return the created board."""

    members = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        required=False,
        write_only=True,
    )
    member_count = serializers.IntegerField(
        source="members.count",
        read_only=True,
    )
    ticket_count = serializers.IntegerField(
        source="tasks.count",
        read_only=True,
    )
    tasks_to_do_count = serializers.SerializerMethodField()
    tasks_high_prio_count = serializers.SerializerMethodField()
    owner_id = serializers.IntegerField(
        source="owner.id",
        read_only=True,
    )

    class Meta:
        model = Board
        fields = [
            "id",
            "title",
            "members",
            "member_count",
            "ticket_count",
            "tasks_to_do_count",
            "tasks_high_prio_count",
            "owner_id",
        ]
        read_only_fields = [
            "id",
            "member_count",
            "ticket_count",
            "tasks_to_do_count",
            "tasks_high_prio_count",
            "owner_id",
        ]

    def get_tasks_to_do_count(self, obj):
        """Return the number of tasks with to-do status."""
        return obj.tasks.filter(status="to-do").count()

    def get_tasks_high_prio_count(self, obj):
        """Return the number of high-priority tasks."""
        return obj.tasks.filter(priority="high").count()


class BoardUpdateSerializer(serializers.ModelSerializer):
    """Validate board updates and return owner and member data."""

    members = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        required=False,
        write_only=True,
    )
    owner_data = BoardMemberSerializer(
        source="owner",
        read_only=True,
    )
    members_data = BoardMemberSerializer(
        source="members",
        many=True,
        read_only=True,
    )

    class Meta:
        model = Board
        fields = [
            "id",
            "title",
            "members",
            "owner_data",
            "members_data",
        ]
        read_only_fields = [
            "id",
            "owner_data",
            "members_data",
        ]