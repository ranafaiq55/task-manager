from rest_framework import viewsets, permissions
from .models import Project, Task, Comment
from .serializers import ProjectSerializer, TaskSerializer, CommentSerializer
from activity.models import ActivityLog

class ProjectViewSet(viewsets.ModelViewSet):
    serializer_class = ProjectSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return Project.objects.all()
        return Project.objects.filter(owner=user)

    def perform_create(self, serializer):
        project = serializer.save(owner=self.request.user)
        ActivityLog.objects.create(
            user=self.request.user,
            action="created",
            model_name="Project",
            object_id=project.id
        )

class TaskViewSet(viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return Task.objects.all()
        return Task.objects.filter(project__owner=user)

    def perform_create(self, serializer):
        task = serializer.save()
        ActivityLog.objects.create(
            user=self.request.user,
            action="created",
            model_name="Task",
            object_id=task.id
        )

class CommentViewSet(viewsets.ModelViewSet):
    serializer_class = CommentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return Comment.objects.all()
        return Comment.objects.filter(user=user)

    def perform_create(self, serializer):
        comment = serializer.save(user=self.request.user)
        ActivityLog.objects.create(
            user=self.request.user,
            action="created",
            model_name="Comment",
            object_id=comment.id
        )
