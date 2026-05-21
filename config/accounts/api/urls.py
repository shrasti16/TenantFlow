from django.urls import path
from rest_framework_simplejwt.views import (
    TokenRefreshView,
)
from .views import MeAPIView, SignupAPIView, CustomLoginAPIView

urlpatterns = [
    path("login/", CustomLoginAPIView.as_view()),
    path("refresh/", TokenRefreshView.as_view()),
    path("me/", MeAPIView.as_view()),
    path("signup/", SignupAPIView.as_view())
]