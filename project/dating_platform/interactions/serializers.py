from rest_framework import serializers
from .models import Interaction, ViewHistory, Match, DateInvitation
from users.serializers import UserSerializer


class InteractionSerializer(serializers.ModelSerializer):
    from_user = UserSerializer(read_only=True)
    to_user = UserSerializer(read_only=True)
    to_user_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = Interaction
        fields = ['id', 'from_user', 'to_user', 'to_user_id', 'action', 'created_at']
        read_only_fields = ['from_user', 'created_at']


class ViewHistorySerializer(serializers.ModelSerializer):
    viewer = UserSerializer(read_only=True)
    viewed = UserSerializer(read_only=True)

    class Meta:
        model = ViewHistory
        fields = ['id', 'viewer', 'viewed', 'viewed_at']
        read_only_fields = ['viewer', 'viewed_at']


class MatchSerializer(serializers.ModelSerializer):
    user1 = UserSerializer(read_only=True)
    user2 = UserSerializer(read_only=True)

    class Meta:
        model = Match
        fields = ['id', 'user1', 'user2', 'matched_at']
        read_only_fields = ['matched_at']


class DateInvitationSerializer(serializers.ModelSerializer):
    from_user = UserSerializer(read_only=True)
    to_user = UserSerializer(read_only=True)
    to_user_id = serializers.IntegerField(write_only=True)

    class Meta:
        model = DateInvitation
        fields = ['id', 'from_user', 'to_user', 'to_user_id', 'message', 'status', 'created_at', 'updated_at']
        read_only_fields = ['from_user', 'status', 'created_at', 'updated_at']