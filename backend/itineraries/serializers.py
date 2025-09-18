from rest_framework import serializers
from .models import Itinerary, VisitedPlace
from locations.serializers import LocationSerializer


class VisitedPlaceSerializer(serializers.ModelSerializer):
	location = LocationSerializer(read_only=True)
	location_id = serializers.PrimaryKeyRelatedField(queryset=VisitedPlace._meta.get_field('location').remote_field.model.objects.all(), source='location', write_only=True)

	class Meta:
		model = VisitedPlace
		fields = ('id', 'location', 'location_id', 'visited_at', 'order', 'note')


class ItinerarySerializer(serializers.ModelSerializer):
	visited_places = VisitedPlaceSerializer(many=True, read_only=True)

	class Meta:
		model = Itinerary
		fields = ('id', 'title', 'description', 'created_at', 'visited_places') 