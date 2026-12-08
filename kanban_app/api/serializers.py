from django.contrib.auth import get_user_model
from rest_framework import serializers

from kanban_app.models import Board
from task_app.api.serializers import TaskSerializer

User = get_user_model()


class BoardMemberSerializer(serializers.ModelSerializer):
    class Meta:
        model = User
        fields = ["id", "email", "fullname"]


class BoardSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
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
    members = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(),
        many=True,
        required=False,
    )
    members_data = BoardMemberSerializer(
        source="members",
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
            "tasks",
            "member_count",
            "ticket_count",
            "tasks_to_do_count",
            "tasks_high_prio_count",
            "owner_id",
            "members",
            "members_data",
        ]
        read_only_fields = [
            "id",
            "owner_id",
            "member_count",
            "ticket_count",
            "tasks_to_do_count",
            "tasks_high_prio_count",
            "members_data",
        ]

    def get_tasks_to_do_count(self, obj):
        return obj.tasks.filter(status="to-do").count()

    def get_tasks_high_prio_count(self, obj):
        return obj.tasks.filter(priority="high").count()