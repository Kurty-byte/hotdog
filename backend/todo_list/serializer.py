from rest_framework import serializers
from .models import Task

class TaskSerializer(serializers.ModelSerializer):
    """
    TaskSerializer serializes Task model instances to JSON and deserializes JSON to Task instances.
    Fields included: id, text, done, deleted, created_at, updated_at
    """
    class Meta:
        model = Task
        # fields = ['id', 'text', 'done', 'deleted', 'created_at', 'updated_at']
        fields = '__all__'