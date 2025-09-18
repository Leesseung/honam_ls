from django.contrib import admin
from .models import UserProfile


@admin.register(UserProfile)
class UserProfileAdmin(admin.ModelAdmin):
    list_display = ('user', 'age', 'gender', 'get_preferences', 'trait', 'budget', 'companion', 'profile_completed', 'completion_percentage')
    list_filter = ('gender', 'trait', 'budget', 'companion', 'profile_completed')
    search_fields = ('user__username', 'user__email')
    readonly_fields = ('completion_percentage', 'created_at', 'updated_at')
    
    fieldsets = (
        ('기본 정보', {
            'fields': ('user', 'age', 'gender')
        }),
        ('여행 취향', {
            'fields': ('preferences', 'trait', 'budget', 'companion', 'duration')
        }),
        ('위치 정보', {
            'fields': ('current_latitude', 'current_longitude')
        }),
        ('추가 선호도', {
            'fields': ('food_preferences', 'activity_level', 'crowd_preference')
        }),
        ('메타 정보', {
            'fields': ('profile_completed', 'completion_percentage', 'created_at', 'updated_at')
        }),
    )
    
    def get_preferences(self, obj):
        """선호도 목록을 문자열로 표시"""
        if obj.preferences:
            return ', '.join(obj.preferences)
        return '-'
    get_preferences.short_description = '선호도'
    
    def completion_percentage(self, obj):
        """완성도 퍼센트 표시"""
        return f"{obj.get_completion_percentage()}%"
    completion_percentage.short_description = '완성도'
