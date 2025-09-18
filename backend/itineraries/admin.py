from django.contrib import admin
from .models import Itinerary, VisitedPlace


class VisitedPlaceInline(admin.TabularInline):
	model = VisitedPlace
	extra = 0


@admin.register(Itinerary)
class ItineraryAdmin(admin.ModelAdmin):
	list_display = ('title', 'user', 'created_at')
	search_fields = ('title', 'user__username')
	inlines = [VisitedPlaceInline]


@admin.register(VisitedPlace)
class VisitedPlaceAdmin(admin.ModelAdmin):
	list_display = ('itinerary', 'location', 'order', 'visited_at')
	list_filter = ('itinerary',)
