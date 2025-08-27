from rest_framework.routers import DefaultRouter
from .views import ProjectViewSet, TaskViewSet, SubTaskViewSet, CommentViewSet, TaskAttachmentViewSet, TagViewSet

router = DefaultRouter()
router.register(r'projects', ProjectViewSet, basename='project')
router.register(r'tasks', TaskViewSet, basename='task')
router.register(r'subtasks', SubTaskViewSet, basename='subtask')
router.register(r'comments', CommentViewSet, basename='comment')
router.register(r'attachments', TaskAttachmentViewSet, basename='attachment')
router.register(r'tags', TagViewSet, basename='tag')

urlpatterns = router.urls
