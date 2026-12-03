from django.contrib.auth import get_user_model
from rest_framework import serializers

from task_app.models import Task


User = get_user_model()


class TaskSerializer(serializers.ModelSerializer):
    assignee = serializers.SerializerMethodField()
    reviewer = serializers.SerializerMethodField()

    assignee_id = serializers.PrimaryKeyRelatedField(
        source="assignee",
        queryset=User.objects.all(),
        write_only=True,
        required=False,
        allow_null=True,
    )
    reviewer_id = serializers.PrimaryKeyRelatedField(
        source="reviewer",
        queryset=User.objects.all(),
        write_only=True,
        required=False,
        allow_null=True,
    )
    comments_count = serializers.IntegerField(
        source="comments.count",
        read_only=True,
    )

    class Meta:
        model = Task
        fields = [
            "id",
            "board",
            "title",
            "description",
            "status",
            "priority",
            "assignee",
            "reviewer",
            "assignee_id",
            "reviewer_id",
            "due_date",
            "comments_count",
        ]

    def validate(self, data):
        board = data.get(
            "board",
            self.instance.board if self.instance else None,
        )

        for field in ["assignee", "reviewer"]:
            user = data.get(field)

            if user and not board.members.filter(id=user.id).exists():
                raise serializers.ValidationError(
                    {field: "User must be a board member."}
                )

        return data

    def get_assignee(self, obj):
        return self._get_user_data(obj.assignee)

    def get_reviewer(self, obj):
        return self._get_user_data(obj.reviewer)

    def _get_user_data(self, user):
        if user is None:
            return None
        return {
            "id": user.id,
            "email": user.email,
            "fullname": user.fullname,
        }

def validate(self, data):
    board = data.get("board", self.instance.board if self.instance else None)

    for field in ["assignee", "reviewer"]:
        user = data.get(field)
        if user and not board.members.filter(id=user.id).exists():
            raise serializers.ValidationError(
                {field: "User must be a board member."}
            )

    return data

    def get_assignee(self, obj):
        return self._get_user_data(obj.assignee)

    def get_reviewer(self, obj):
        return self._get_user_data(obj.reviewer)

    def _get_user_data(self, user):
        if user is None:
            return None
        return {
            "id": user.id,
            "email": user.email,
            "fullname": user.fullname,
        }