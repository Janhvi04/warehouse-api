from rest_framework_simplejwt.serializers import TokenObtainPairSerializer
from rest_framework import serializers
from .models import CustomUser

class CustomeTokenObtainPairSerializer(TokenObtainPairSerializer):

    @classmethod
    def get_token(cls, user):
        token = super().get_token(user)

        token['username'] = user.username

        if user.is_superuser or user.role == 'admin':
            token['role'] = 'admin'
        else:
            token['role'] = user.role 
        
        return token
    
    def validate(self, attrs):
        data = super().validate(attrs)

        role = (
            'admin'
            if self.user.is_superuser or self.user.role == 'admin'
            else self.user.role
        )

        data['user'] = {
            'id': self.user.id,
            'username':self.user.username,
            'role':role,
        }

        return data
    


class UserManagementSerializer(serializers.ModelSerializer):
    password = serializers.CharField(
        write_only=True,
        required=True,
        min_length=8
    )

    class Meta:
        model = CustomUser
        fields = [
            'id',
            'username',
            'email',
            'role',
            'is_active',
            'password'
        ]
        read_only_fields = ['id']

    def to_representation(self, instance):
        data = super().to_representation(instance)

        if instance.is_superuser or instance.role == "admin":
            data["role"] = "admin"

        return data

    def create(self, validated_data):
        password = validated_data.pop('password')

        user = CustomUser.objects.create_user(
            password=password,
            **validated_data
        )

        return user


class UserUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomUser
        fields = ['email', 'role', 'is_active']

    def validate_role(self, value):
        if value not in ['auditor', 'technician']:
            raise serializers.ValidationError(
                "You can assign only Auditor or Technician roles."
            )
        return value

    def validate(self, attrs):
        user = self.instance
        request_user = self.context['request'].user

        if user.id == request_user.id:
            if attrs.get('role', user.role) != 'admin' and not user.is_superuser:
                raise serializers.ValidationError(
                    "You cannot remove your own Admin role."
                )

            if attrs.get('is_active', user.is_active) is False:
                raise serializers.ValidationError(
                    "You cannot deactivate your own account."
                )

        if user.is_superuser:
            if 'role' in attrs or attrs.get('is_active') is False:
                raise serializers.ValidationError(
                    "Superuser accounts cannot be demoted or deactivated here."
                )

        return attrs


class PasswordResetSerializer(serializers.Serializer):
    new_password = serializers.CharField(
        write_only=True,
        min_length=8,
        required=True
    )
