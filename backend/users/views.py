from django.shortcuts import render
from rest_framework import generics, permissions
from rest_framework_simplejwt.views import TokenObtainPairView, TokenRefreshView
from .serializers import UserSignupSerializer, UserProfileSerializer
from .models import UserProfile


# Create your views here.


class SignupView(generics.CreateAPIView):
	serializer_class = UserSignupSerializer
	permission_classes = [permissions.AllowAny]


class ProfileView(generics.RetrieveUpdateAPIView):
	serializer_class = UserProfileSerializer
	permission_classes = [permissions.IsAuthenticated]

	def get_object(self):
		profile, _ = UserProfile.objects.get_or_create(user=self.request.user)
		return profile
