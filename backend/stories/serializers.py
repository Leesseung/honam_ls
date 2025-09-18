from rest_framework import serializers
from .models import Story


class StorySerializer(serializers.ModelSerializer):
	class Meta:
		model = Story
		fields = ('id', 'title', 'content', 'location', 'author', 'image_url', 'audio_url', 'created_at')
		read_only_fields = ('author',) 