from django.urls import path
from .views import *

urlpatterns = [
    path('tasks/', TaskListView.as_view(), name='task-list'),
    path('tasks/create/', TaskCreateView.as_view(), name='task-create'),
    path('tasks/<int:id>/', TaskDetailView.as_view(), name='task-detail'),
    path('tasks/update/<int:id>/', TaskUpdateView.as_view(), name='task-update'),
    path('tasks/delete/<int:id>/', TaskDeleteView.as_view(), name='task-delete'),
    path('register/', RegisterView.as_view(), name='register'),
]
