from django.shortcuts import render
from rest_framework import viewsets, permissions
from .models import Location
from .serializers import LocationSerializer


# Create your views here.

class LocationViewSet(viewsets.ModelViewSet):
	queryset = Location.objects.all().order_by('id')
	serializer_class = LocationSerializer
	permission_classes = [permissions.AllowAny]
