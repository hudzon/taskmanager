from django.urls import path, include
from rest_framework.routers import DefaultRouter

from tasks.views import TaskViewSet, CommentViewSet

router = DefaultRouter()
router.register(r'tasks', TaskViewSet)

comment_list = CommentViewSet.as_view({'get': 'list', 'post': 'create'})
comment_detail = CommentViewSet.as_view({
    'get': 'retrieve',
    'put': 'update',
    'patch': 'partial_update',
    'delete': 'destroy'
})

urlpatterns = [
    path('', include(router.urls)),
    path('tasks/<int:task_pk>/comments/', comment_list,
         name='task-comments-list'),
    path('tasks/<int:task_pk>/comments/<int:pk>/', comment_detail,
         name='task-comments-detail'),
]