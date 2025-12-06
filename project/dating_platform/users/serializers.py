from rest_framework import serializers
from django.contrib.auth.password_validation import validate_password
from .models import User, Photo


class PhotoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Photo
        fields = ['id', 'image', 'is_main', 'uploaded_at']
        read_only_fields = ['uploaded_at']


class UserSerializer(serializers.ModelSerializer):
    photos = PhotoSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = [
            'id', 'email', 'username', 'first_name', 'last_name',
            'middle_name', 'gender', 'age', 'city', 'hobbies',
            'status', 'likes_count', 'is_profile_public', 'photos'
        ]
        read_only_fields = ['likes_count']


class UserRegistrationSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, required=True, validators=[validate_password])
    password2 = serializers.CharField(write_only=True, required=True)

    class Meta:
        model = User
        fields = [
            'email', 'username', 'password', 'password2',
            'first_name', 'last_name', 'middle_name',
            'gender', 'age', 'city', 'hobbies', 'status'
        ]

    def validate(self, attrs):
        if attrs['password'] != attrs['password2']:
            raise serializers.ValidationError({"password": "Пароли не совпадают"})
        return attrs

    def validate_age(self, value):
        if value < 18:
            raise serializers.ValidationError("Возраст должен быть не менее 18 лет")
        if value > 100:
            raise serializers.ValidationError("Возраст должен быть не более 100 лет")
        return value

    def create(self, validated_data):
        validated_data.pop('password2')
        user = User.objects.create_user(**validated_data)
        return user


class UserProfileSerializer(serializers.ModelSerializer):
    photos = PhotoSerializer(many=True, read_only=True)

    class Meta:
        model = User
        fields = [
            'id', 'email', 'username', 'first_name', 'last_name',
            'middle_name', 'gender', 'age', 'city', 'hobbies',
            'status', 'likes_count', 'is_profile_public', 'photos'
        ]
        read_only_fields = ['email', 'username', 'likes_count']