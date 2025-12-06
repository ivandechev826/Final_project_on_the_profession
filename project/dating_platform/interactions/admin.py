from django.contrib import admin
from .models import Interaction, ViewHistory, Match, DateInvitation


@admin.register(Interaction)
class InteractionAdmin(admin.ModelAdmin):
    list_display = ['from_user', 'to_user', 'action', 'created_at']
    list_filter = ['action', 'created_at']
    search_fields = ['from_user__username', 'to_user__username']


@admin.register(ViewHistory)
class ViewHistoryAdmin(admin.ModelAdmin):
    list_display = ['viewer', 'viewed', 'viewed_at']
    list_filter = ['viewed_at']
    search_fields = ['viewer__username', 'viewed__username']


@admin.register(Match)
class MatchAdmin(admin.ModelAdmin):
    list_display = ['user1', 'user2', 'matched_at']
    list_filter = ['matched_at']
    search_fields = ['user1__username', 'user2__username']


@admin.register(DateInvitation)
class DateInvitationAdmin(admin.ModelAdmin):
    list_display = ['from_user', 'to_user', 'status', 'created_at']
    list_filter = ['status', 'created_at']
    search_fields = ['from_user__username', 'to_user__username']
