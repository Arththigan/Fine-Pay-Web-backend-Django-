from rest_framework import serializers
from .models import CustomUser
from django.contrib.auth.hashers import make_password


class UserSerializer(serializers.ModelSerializer):
    password2 = serializers.CharField(write_only=True)  # ✅ add confirm password

    class Meta:
        model = CustomUser
        fields = ['id', 'username', 'license_or_nic', 'role', 'password', 'password2']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def validate(self, data):
        # ✅ Check password == password2
        if data['password'] != data['password2']:
            raise serializers.ValidationError({"password": "Passwords do not match."})
        return data

    def create(self, validated_data):
        validated_data.pop('password2')  # ✅ remove password2 before saving
        validated_data['password'] = make_password(validated_data['password'])
        return super().create(validated_data)
