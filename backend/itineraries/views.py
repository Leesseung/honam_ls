from rest_framework import viewsets, permissions, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Itinerary, VisitedPlace
from .serializers import ItinerarySerializer, VisitedPlaceSerializer


class ItineraryViewSet(viewsets.ModelViewSet):
	serializer_class = ItinerarySerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return Itinerary.objects.filter(user=self.request.user).order_by('-created_at')

	def perform_create(self, serializer):
		serializer.save(user=self.request.user)

	@action(detail=True, methods=['post'])
	def add_place(self, request, pk=None):
		itinerary = self.get_object()
		serializer = VisitedPlaceSerializer(data=request.data)
		serializer.is_valid(raise_exception=True)
		serializer.save(itinerary=itinerary)
		return Response(serializer.data, status=status.HTTP_201_CREATED)


class VisitedPlaceViewSet(viewsets.ModelViewSet):
	serializer_class = VisitedPlaceSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_queryset(self):
		return VisitedPlace.objects.filter(itinerary__user=self.request.user).order_by('itinerary', 'order')

	def perform_create(self, serializer):
		# 이 메서드는 ItineraryViewSet.add_place에서 사용됨
		pass
