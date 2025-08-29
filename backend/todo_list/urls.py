from django.urls import path
from .views import TaskListCreateAPIView, TaskRetrieveUpdateDestroyAPIView, get_all

# API endpoints for Task CRUD operations
urlpatterns = [
    # List all tasks and create a new task
    path('tasks/', TaskListCreateAPIView.as_view(), name='task-list-create'),
    path('get_tasks/', get_all, name='task-list-create'),
    # Retrieve, update, or delete a specific task
    path('tasks/<int:pk>/', TaskRetrieveUpdateDestroyAPIView.as_view(), name='task-detail'),
]
