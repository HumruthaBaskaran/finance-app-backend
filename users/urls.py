from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import LoginView, RegisterView, UserViewSet

router = DefaultRouter()
router.register('users', UserViewSet)

urlpatterns = [
    path('auth/register/', RegisterView.as_view()),
    path('auth/login/', LoginView.as_view()),
]

urlpatterns += router.urls