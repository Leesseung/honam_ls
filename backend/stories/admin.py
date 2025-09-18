from django.contrib import admin
from .models import Story


@admin.register(Story)
class StoryAdmin(admin.ModelAdmin):
	list_display = ('title', 'location', 'author', 'created_at')
	search_fields = ('title', 'content', 'author__username', 'location__name')
	list_filter = ('location',)
