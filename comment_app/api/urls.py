from django.urls import path

from .views import CommentDeleteView, CommentListCreateView

urlpatterns = [
    path(
        "tasks/<int:task_id>/comments/",
        CommentListCreateView.as_view(),
        name="task-comments",
    ),
    path(
        "tasks/<int:task_id>/comments/<int:pk>/",
        CommentDeleteView.as_view(),
        name="comment-delete",
    ),
]