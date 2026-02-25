from rest_framework import serializers
from .models import User, CaseWorkerProfile


class CaseWorkerCreateSerializer(serializers.ModelSerializer):

    username = serializers.CharField(write_only=True)
    password = serializers.CharField(write_only=True)

    class Meta:

        model = CaseWorkerProfile

        fields = [
            'id',
            'username',
            'password',
            'name',
            'email',
            'phone',
            'gender',
            'dob'
        ]


    def create(self, validated_data):

        username = validated_data.pop('username')
        password = validated_data.pop('password')

        user = User.objects.create_user(
            username=username,
            password=password,
            role='CASEWORKER',
            is_active=True
        )

        profile = CaseWorkerProfile.objects.create(
            user=user,
            **validated_data
        )

        return profile


class CaseWorkerReadSerializer(serializers.ModelSerializer):
    username = serializers.CharField(source='user.username')
    role = serializers.CharField(source='user.role')
    is_active = serializers.BooleanField(source='user.is_active')

    class Meta:
        model = CaseWorkerProfile

        fields = [
            'id',
            'username',
            'role',
            'is_active',
            'name',
            'email',
            'phone',
            'gender',
            'dob'
        ]
