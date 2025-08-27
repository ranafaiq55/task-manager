from rest_framework import viewsets, permissions
from .models import Project, Task, Comment, SubTask, TaskAttachment, Tag
from .serializers import ProjectSerializer, TaskSerializer, CommentSerializer, SubTaskSerializer, TaskAttachmentSerializer,TagSerializer
from activity.models import ActivityLog

class TagViewSet(viewsets.ModelViewSet):
    serializer_class = TagSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return Tag.objects.all()
        return Tag.objects.filter(owner=user)

    def perform_create(self, serializer):
        serializer.save(owner=self.request.user)

class TaskAttachmentViewSet(viewsets.ModelViewSet):
    serializer_class = TaskAttachmentSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return TaskAttachment.objects.all()
        return TaskAttachment.objects.filter(task__project__owner=user)

class SubTaskViewSet(viewsets.ModelViewSet):
    serializer_class = SubTaskSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return SubTask.objects.all()
        return SubTask.objects.filter(task__project__owner=user)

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
