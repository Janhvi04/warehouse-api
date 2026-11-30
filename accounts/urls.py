from django.urls import path
from rest_framework_simplejwt.views import TokenRefreshView

from .views import( CustomeTokenObtainPairView,
                    UserListCreateView,
                    UserUpdateView,
                    PasswordResetView,)

urlpatterns = [
    path(
        'login/',
        CustomeTokenObtainPairView.as_view(),
        name='token_obtain_pair'
        ),
    path(
        'refresh/',
        TokenRefreshView.as_view(),
        name='token_refresh'),

    path('users/', UserListCreateView.as_view(), name='user-list-create'),
    path('users/<int:pk>/', UserUpdateView.as_view(), name='user-update'),
    path(
        'users/<int:pk>/reset-password/',
        PasswordResetView.as_view(),
        name='password-reset'
    ),
]