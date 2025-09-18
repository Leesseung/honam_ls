from django.conf import settings
from django.db import models
from locations.models import Location


class Itinerary(models.Model):
	user = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='itineraries')
	title = models.CharField(max_length=200)
	description = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return f"{self.title} by {self.user.username}"


class VisitedPlace(models.Model):
	itinerary = models.ForeignKey(Itinerary, on_delete=models.CASCADE, related_name='visited_places')
	location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='visits')
	visited_at = models.DateTimeField(null=True, blank=True)
	order = models.PositiveIntegerField(default=1)
	note = models.TextField(blank=True)

	class Meta:
		ordering = ['order', 'id']

	def __str__(self) -> str:
		return f"{self.order}. {self.location.name}"
