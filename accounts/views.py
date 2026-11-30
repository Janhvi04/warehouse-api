from rest_framework_simplejwt.views import TokenObtainPairView
from .serializers import CustomeTokenObtainPairSerializer
from rest_framework import generics, status
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.views import APIView

from .models import CustomUser
from .serializers import (
    CustomeTokenObtainPairSerializer,
    UserManagementSerializer,
    UserUpdateSerializer,
    PasswordResetSerializer,
)


class CustomeTokenObtainPairView(TokenObtainPairView):
    serializer_class = CustomeTokenObtainPairSerializer



class IsAdminUserRole(IsAuthenticated):
    def has_permission(self, request, view):
        return (
            super().has_permission(request, view)
            and (
                request.user.is_superuser
                or request.user.role == 'admin'
            )
        )


class UserListCreateView(generics.ListCreateAPIView):
    queryset = CustomUser.objects.all().order_by('id')
    serializer_class = UserManagementSerializer
    permission_classes = [IsAdminUserRole]

    def get_serializer_class(self):
        if self.request.method == 'POST':
            return UserManagementSerializer
        return UserManagementSerializer


class UserUpdateView(generics.UpdateAPIView):
    queryset = CustomUser.objects.all()
    serializer_class = UserUpdateSerializer
    permission_classes = [IsAdminUserRole]
    http_method_names = ['patch', 'head', 'options']


class PasswordResetView(APIView):
    permission_classes = [IsAdminUserRole]

    def post(self, request, pk):
        try:
            user = CustomUser.objects.get(pk=pk)
        except CustomUser.DoesNotExist:
            return Response(
                {"error": "User not found"},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = PasswordResetSerializer(data=request.data)

        if serializer.is_valid():
            user.set_password(serializer.validated_data['new_password'])
            user.save()

            return Response(
                {"message": "Password reset successfully"},
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )
