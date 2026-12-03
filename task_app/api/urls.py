from django.urls import path

from .views import TaskViewSet

urlpatterns = [
    path(
        "tasks/assigned-to-me/",
        TaskViewSet.as_view({"get": "assigned_to_me"}),
        name="tasks-assigned-to-me",
    ),
    path(
        "tasks/reviewing/",
        TaskViewSet.as_view({"get": "reviewing"}),
        name="tasks-reviewing",
    ),
    path(
        "tasks/",
        TaskViewSet.as_view({
            "get": "list",
            "post": "create",
        }),
        name="tasks",
    ),
    path(
        "tasks/<int:pk>/",
        TaskViewSet.as_view({
            "patch": "partial_update",
            "delete": "destroy",
        }),
        name="task-detail",
    ),
]