from django.shortcuts import render

# Create your views here.
# views.py
# This file defines API views for CRUD operations on Task objects using Django REST Framework.

from rest_framework import generics
from .models import Task
from .serializer import TaskSerializer
from rest_framework.decorators import api_view
from rest_framework.response import Response

class TaskListCreateAPIView(generics.ListCreateAPIView):
	"""
	GET: List all tasks (not deleted)
	POST: Create a new task
	"""
	# queryset = Task.objects.filter(deleted=False)
	queryset = Task.objects.all()
	serializer_class = TaskSerializer

class TaskRetrieveUpdateDestroyAPIView(generics.RetrieveUpdateDestroyAPIView):
	"""
	GET: Retrieve a task
	PUT/PATCH: Update a task
	DELETE: Mark a task as deleted (soft delete)
	"""
	queryset = Task.objects.all()
	serializer_class = TaskSerializer

	def perform_destroy(self, instance):
		# Soft delete: set deleted=True instead of removing from DB
		instance.deleted = True
		instance.save()

@api_view(['GET'])
def get_all(request):
	tasks = Task.objects.all()
	serializer = TaskSerializer(tasks, many=True)
	return Response(serializer.data)
