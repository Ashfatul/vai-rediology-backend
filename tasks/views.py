from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Task
from .serializers import TaskSerializer
from datetime import date

class TaskViewSet(viewsets.ModelModelViewSet if hasattr(viewsets, 'ModelModelViewSet') else viewsets.ModelViewSet):
    serializer_class = TaskSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Task.objects.filter(user=self.request.user)
        selected_date = self.request.query_params.get('date')
        if selected_date:
            queryset = queryset.filter(due_date=selected_date)
        return queryset

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
