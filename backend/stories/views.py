from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Story
from .serializers import StorySerializer


# Create your views here.

class StoryViewSet(viewsets.ModelViewSet):
	queryset = Story.objects.all().order_by('-created_at')
	serializer_class = StorySerializer
	permission_classes = [permissions.IsAuthenticatedOrReadOnly]

	def perform_create(self, serializer):
		serializer.save(author=self.request.user)
