from django.conf import settings
from django.db import models


class UserProfile(models.Model):
    PREFERENCE_CHOICES = [
        ('food', '맛집'),
        ('history', '역사'),
        ('nature', '자연'),
        ('culture', '문화'),
        ('activity', '액티비티'),
    ]
    
    TRAIT_CHOICES = [
        ('active', '활동적'),
        ('calm', '조용함'),
        ('adventure', '모험적'),
        ('relaxed', '여유로운'),
    ]
    
    TRANSPORT_CHOICES = [
        ('car', '자차'),
        ('public', '대중교통'),
        ('walk', '도보'),
        ('bike', '자전거'),
    ]
    
    BUDGET_CHOICES = [
        ('low', '10만원 이하'),
        ('medium', '10-30만원'),
        ('high', '30만원 이상'),
    ]
    
    COMPANION_CHOICES = [
        ('solo', '혼자'),
        ('couple', '연인/부부'),
        ('family', '가족'),
        ('friends', '친구들'),
    ]
    
    DURATION_CHOICES = [
        ('half_day', '반나절'),
        ('one_day', '당일'),
        ('two_days', '1박 2일'),
        ('long_term', '2박 이상'),
    ]

    user = models.OneToOneField(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='profile')
    
    # 기본 정보
    age = models.PositiveIntegerField(null=True, blank=True)
    gender = models.CharField(max_length=10, choices=[('male', '남성'), ('female', '여성'), ('other', '기타')], blank=True)
    
    # 여행 취향
    preferences = models.JSONField(default=list, help_text="여러 취향 선택 가능")
    trait = models.CharField(max_length=20, choices=TRAIT_CHOICES, blank=True)
    transport = models.CharField(max_length=20, choices=TRANSPORT_CHOICES, blank=True)
    budget = models.CharField(max_length=20, choices=BUDGET_CHOICES, blank=True)
    companion = models.CharField(max_length=20, choices=COMPANION_CHOICES, blank=True)
    duration = models.CharField(max_length=20, choices=DURATION_CHOICES, blank=True)
    
    # 위치 정보
    current_latitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    current_longitude = models.DecimalField(max_digits=9, decimal_places=6, null=True, blank=True)
    
    # 추가 선호도
    food_preferences = models.JSONField(default=list, help_text="음식 선호도")
    activity_level = models.IntegerField(default=5, help_text="활동 강도 (1-10)")
    crowd_preference = models.IntegerField(default=5, help_text="사람 많은 곳 선호도 (1-10)")
    
    # 메타 정보
    profile_completed = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self) -> str:
        return f"Profile of {self.user.username}"
    
    def get_completion_percentage(self):
        """프로필 완성도 계산"""
        fields = [
            self.age, self.gender, self.preferences, self.trait, 
            self.transport, self.budget, self.companion, self.duration,
            self.current_latitude, self.activity_level
        ]
        completed_fields = sum(1 for field in fields if field)
        return int((completed_fields / len(fields)) * 100)
    
    def is_ready_for_recommendation(self):
        """추천 가능 여부 확인"""
        essential_fields = [
            self.preferences, self.trait, self.budget, self.companion
        ]
        return all(field for field in essential_fields)
