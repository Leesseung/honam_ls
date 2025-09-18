from rest_framework import serializers


class RecommendationItemSerializer(serializers.Serializer):
	location_id = serializers.IntegerField()
	score = serializers.FloatField()
	reason = serializers.CharField(allow_blank=True)


class RecommendationResponseSerializer(serializers.Serializer):
	items = RecommendationItemSerializer(many=True) 