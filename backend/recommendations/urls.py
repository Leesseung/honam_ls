from django.urls import path
from .views import SmartRecommendView, QuickRecommendView, PopularLocationsView

urlpatterns = [
	path('smart/', SmartRecommendView.as_view(), name='smart_recommend'),
	path('quick/', QuickRecommendView.as_view(), name='quick_recommend'),
	path('popular/', PopularLocationsView.as_view(), name='popular'),
	# 기존 호환성을 위해 유지
	path('recommend/', SmartRecommendView.as_view(), name='recommend'),
]
