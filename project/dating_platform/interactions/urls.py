from django.urls import path
from .views import (
    RandomProfileView,
    InteractionCreateView,
    ViewHistoryListView,
    LikedUsersListView,
    DislikedUsersListView,
    ReceivedLikesListView,
    MatchListView,
    DateInvitationCreateView,
    DateInvitationListView,
    DateInvitationUpdateView
)

urlpatterns = [
    path('random/', RandomProfileView.as_view(), name='random-profile'),
    path('interact/', InteractionCreateView.as_view(), name='interaction-create'),
    path('history/', ViewHistoryListView.as_view(), name='view-history'),
    path('liked/', LikedUsersListView.as_view(), name='liked-users'),
    path('disliked/', DislikedUsersListView.as_view(), name='disliked-users'),
    path('received-likes/', ReceivedLikesListView.as_view(), name='received-likes'),
    path('matches/', MatchListView.as_view(), name='matches'),
    path('invitations/', DateInvitationListView.as_view(), name='invitation-list'),
    path('invitations/create/', DateInvitationCreateView.as_view(), name='invitation-create'),
    path('invitations/<int:pk>/update/', DateInvitationUpdateView.as_view(), name='invitation-update'),
]