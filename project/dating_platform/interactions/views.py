from rest_framework import generics, status, views, serializers
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from django.db.models import Q
from django.shortcuts import get_object_or_404
import random
from .models import Interaction, ViewHistory, Match, DateInvitation
from .serializers import (
    InteractionSerializer,
    ViewHistorySerializer,
    MatchSerializer,
    DateInvitationSerializer)
from users.models import User
from users.serializers import UserSerializer
from rest_framework import serializers

class RandomProfileView(views.APIView):
    permission_classes = [IsAuthenticated]

    def get(self, request):
        gender = request.query_params.get('gender')
        age_min = request.query_params.get('age_min')
        age_max = request.query_params.get('age_max')
        city = request.query_params.get('city')
        status_filter = request.query_params.get('status')

        interacted_ids = Interaction.objects.filter(
            from_user=request.user
        ).values_list('to_user_id', flat=True)

        queryset = User.objects.exclude(
            Q(id=request.user.id) | Q(id__in=interacted_ids)
        ).prefetch_related('photos')

        if gender:
            queryset = queryset.filter(gender=gender)
        if age_min:
            queryset = queryset.filter(age__gte=age_min)
        if age_max:
            queryset = queryset.filter(age__lte=age_max)
        if city:
            queryset = queryset.filter(city__icontains=city)
        if status_filter:
            queryset = queryset.filter(status=status_filter)

        users = list(queryset)
        if not users:
            return Response(
                {'detail': 'Нет доступных профилей'},
                status=status.HTTP_404_NOT_FOUND
            )

        random_user = random.choice(users)

        ViewHistory.objects.create(
            viewer=request.user,
            viewed=random_user)
        return Response(UserSerializer(random_user).data)


class InteractionCreateView(generics.CreateAPIView):
    serializer_class = InteractionSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        to_user_id = self.request.data.get('to_user_id')
        to_user = get_object_or_404(User, id=to_user_id)
        action = self.request.data.get('action')

        interaction = serializer.save(
            from_user=self.request.user,
            to_user=to_user
        )

        if action == 'like':
            to_user.likes_count += 1
            to_user.save()

            mutual_like = Interaction.objects.filter(
                from_user=to_user,
                to_user=self.request.user,
                action='like'
            ).exists()

            if mutual_like:
                match_exists = Match.objects.filter(
                    Q(user1=self.request.user, user2=to_user) |
                    Q(user1=to_user, user2=self.request.user)
                ).exists()

                if not match_exists:
                    Match.objects.create(
                        user1=self.request.user,
                        user2=to_user
                    )


class ViewHistoryListView(generics.ListAPIView):
    serializer_class = ViewHistorySerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return ViewHistory.objects.filter(
            viewer=self.request.user
        ).select_related('viewer', 'viewed').prefetch_related('viewed__photos')


class LikedUsersListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        liked_ids = Interaction.objects.filter(
            from_user=self.request.user,
            action='like'
        ).values_list('to_user_id', flat=True)

        return User.objects.filter(id__in=liked_ids).prefetch_related('photos')


class DislikedUsersListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        disliked_ids = Interaction.objects.filter(
            from_user=self.request.user,
            action='dislike'
        ).values_list('to_user_id', flat=True)

        return User.objects.filter(id__in=disliked_ids).prefetch_related('photos')


class ReceivedLikesListView(generics.ListAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        liked_by_ids = Interaction.objects.filter(
            to_user=self.request.user,
            action='like'
        ).values_list('from_user_id', flat=True)

        return User.objects.filter(id__in=liked_by_ids).prefetch_related('photos')


class MatchListView(generics.ListAPIView):
    serializer_class = MatchSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return Match.objects.filter(
            Q(user1=self.request.user) | Q(user2=self.request.user)
        ).select_related('user1', 'user2').prefetch_related('user1__photos', 'user2__photos')


class DateInvitationCreateView(generics.CreateAPIView):
    serializer_class = DateInvitationSerializer
    permission_classes = [IsAuthenticated]

    def perform_create(self, serializer):
        to_user_id = self.request.data.get('to_user_id')
        to_user = get_object_or_404(User, id=to_user_id)

        match_exists = Match.objects.filter(
            Q(user1=self.request.user, user2=to_user) |
            Q(user1=to_user, user2=self.request.user)
        ).exists()

        if not match_exists:
            raise serializers.ValidationError('Можно отправлять приглашения только взаимно понравившимся пользователям')

        serializer.save(from_user=self.request.user, to_user=to_user)


class DateInvitationListView(generics.ListAPIView):
    serializer_class = DateInvitationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DateInvitation.objects.filter(
            to_user=self.request.user
        ).select_related('from_user', 'to_user').prefetch_related('from_user__photos', 'to_user__photos')


class DateInvitationUpdateView(generics.UpdateAPIView):
    serializer_class = DateInvitationSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        return DateInvitation.objects.filter(to_user=self.request.user)

    def update(self, request, *args, **kwargs):
        invitation = self.get_object()
        new_status = request.data.get('status')

        if new_status not in ['accepted', 'rejected']:
            return Response(
                {'detail': 'Статус должен быть accepted или rejected'},
                status=status.HTTP_400_BAD_REQUEST
            )

        invitation.status = new_status
        invitation.save()

        return Response(DateInvitationSerializer(invitation).data)
