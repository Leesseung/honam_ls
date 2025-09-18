from django.contrib.auth.models import User
from rest_framework import serializers
from .models import UserProfile


class UserSignupSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True)

    class Meta:
        model = User
        fields = ('username', 'email', 'password')

    def create(self, validated_data):
        user = User.objects.create_user(
            username=validated_data['username'],
            email=validated_data.get('email', ''),
            password=validated_data['password'],
        )
        UserProfile.objects.create(user=user)
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    completion_percentage = serializers.SerializerMethodField()
    ready_for_recommendation = serializers.SerializerMethodField()
    
    class Meta:
        model = UserProfile
        fields = (
            'age', 'gender', 'preferences', 'trait', 'transport', 
            'budget', 'companion', 'duration',
            'current_latitude', 'current_longitude',
            'food_preferences', 'activity_level', 'crowd_preference',
            'profile_completed', 'completion_percentage', 'ready_for_recommendation'
        )
    
    def get_completion_percentage(self, obj):
        return obj.get_completion_percentage()
    
    def get_ready_for_recommendation(self, obj):
        return obj.is_ready_for_recommendation()
    
    def update(self, instance, validated_data):
        # 프로필 업데이트 시 완성도 자동 계산
        for attr, value in validated_data.items():
            setattr(instance, attr, value)
        
        # 완성도 80% 이상이면 완료로 표시
        instance.profile_completed = instance.get_completion_percentage() >= 80
        instance.save()
        return instance


class UserProfileCreateSerializer(serializers.ModelSerializer):
    """프로필 생성용 간소화된 시리얼라이저"""
    class Meta:
        model = UserProfile
        fields = ('preferences', 'trait', 'budget', 'companion')
