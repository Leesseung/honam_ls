from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import ItineraryViewSet, VisitedPlaceViewSet

router = DefaultRouter()
router.register(r'', ItineraryViewSet, basename='itinerary')
router.register(r'visited-places', VisitedPlaceViewSet, basename='visited-place')

urlpatterns = [
	path('', include(router.urls)),
]
