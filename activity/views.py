from django.shortcuts import render

from rest_framework import viewsets, permissions
from .models import ActivityLog
from .serializers import ActivityLogSerializer

class ActivityLogViewSet(viewsets.ReadOnlyModelViewSet):
    serializer_class = ActivityLogSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        # Admins can see all logs
        if hasattr(user, 'profile') and user.profile.role == 'admin':
            return ActivityLog.objects.all().order_by('-timestamp')
        # Normal users see only their own actions
        return ActivityLog.objects.filter(user=user).order_by('-timestamp')
