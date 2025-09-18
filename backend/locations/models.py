from django.db import models


class Location(models.Model):
	CATEGORY_CHOICES = [
		('sight', '관광지'),
		('food', '식당'),
		('cafe', '카페'),
		('museum', '전시/박물관'),
	]

	name = models.CharField(max_length=200)
	address = models.CharField(max_length=300, blank=True)
	latitude = models.DecimalField(max_digits=9, decimal_places=6)
	longitude = models.DecimalField(max_digits=9, decimal_places=6)
	category = models.CharField(max_length=20, choices=CATEGORY_CHOICES, blank=True)
	description = models.TextField(blank=True)
	created_at = models.DateTimeField(auto_now_add=True)
	updated_at = models.DateTimeField(auto_now=True)

	def __str__(self) -> str:
		return self.name
