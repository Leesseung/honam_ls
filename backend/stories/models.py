from django.conf import settings
from django.db import models
from locations.models import Location


class Story(models.Model):
	title = models.CharField(max_length=200)
	content = models.TextField()
	location = models.ForeignKey(Location, on_delete=models.CASCADE, related_name='stories')
	author = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='stories')
	image_url = models.URLField(blank=True)
	audio_url = models.URLField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return self.title
