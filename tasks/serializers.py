from django.contrib.auth import get_user_model
from rest_framework import serializers

from tasks.models import Task, Comment
from userauth.serializers import UserSerializer

User = get_user_model()


class CommentSerializer(serializers.ModelSerializer):
    author = UserSerializer(read_only=True)

    class Meta:
        model = Comment
        fields = ['id', 'task', 'author', 'text', 'created_at']
        read_only_fields = ['task', 'author']


class TaskSerializer(serializers.ModelSerializer):
    created_by = UserSerializer(read_only=True)
    assigned_to_detail = UserSerializer(source='assigned_to', read_only=True)
    assigned_to = serializers.PrimaryKeyRelatedField(
        queryset=User.objects.all(), write_only=True, required=False)
    comments = CommentSerializer(many=True, read_only=True)

    class Meta:
        model = Task
        fields = ['id', 'title', 'description', 'status', 'created_by',
                  'assigned_to', 'assigned_to_detail', 'created_at',
                  'updated_at', 'comments']
        read_only_fields = ['created_by']
