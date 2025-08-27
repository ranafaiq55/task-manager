from rest_framework import serializers
from .models import Project, Task, SubTask, Comment, TaskAttachment, Tag

class SubTaskSerializer(serializers.ModelSerializer):
    class Meta:
        model = SubTask
        fields = ['id', 'title', 'is_done']

class CommentSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    class Meta:
        model = Comment
        fields = ['id', 'user', 'text', 'created_at']

class TaskAttachmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = TaskAttachment
        fields = ['id', 'file', 'uploaded_at']

class TagSerializer(serializers.ModelSerializer):
    class Meta:
        model = Tag
        fields = ['id', 'name']

class TaskSerializer(serializers.ModelSerializer):
    subtasks = SubTaskSerializer(many=True, read_only=True)
    comments = CommentSerializer(many=True, read_only=True)
    attachments = TaskAttachmentSerializer(many=True, read_only=True)
    tags_detail = TagSerializer(source='tags', many=True, read_only=True)  # nested output
    tags = serializers.PrimaryKeyRelatedField(
        many=True,
        queryset=Tag.objects.all(),
        write_only=True  # for creating/updating
    )

    class Meta:
        model = Task
        fields = ['id','title','status','priority','due_date','project','tags','tags_detail','subtasks','comments','attachments']

class ProjectSerializer(serializers.ModelSerializer):
    tasks = TaskSerializer(many=True, read_only=True)
    total_tasks = serializers.IntegerField(source='tasks.count', read_only=True)
    completed_tasks = serializers.SerializerMethodField()
    pending_tasks = serializers.SerializerMethodField()

    class Meta:
        model = Project
        fields = ['id','name','description','owner','status','tasks','total_tasks','completed_tasks','pending_tasks']

    def get_completed_tasks(self,obj):
        return obj.tasks.filter(status='done').count()

    def get_pending_tasks(self,obj):
        return obj.tasks.filter(status__in=['todo','doing']).count()
