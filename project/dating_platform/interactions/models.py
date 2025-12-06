from django.db import models
from users.models import User


class Interaction(models.Model):
    ACTION_CHOICES = [
        ('like', 'Лайк'),
        ('dislike', 'Дизлайк'),]

    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_interactions',
                                  verbose_name='От кого')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_interactions',
                                verbose_name='Кому')
    action = models.CharField(max_length=10, choices=ACTION_CHOICES, verbose_name='Действие')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата')

    class Meta:
        verbose_name = 'Взаимодействие'
        verbose_name_plural = 'Взаимодействия'
        unique_together = ['from_user', 'to_user']
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.from_user.username} -> {self.to_user.username}: {self.action}"


class ViewHistory(models.Model):
    viewer = models.ForeignKey(User, on_delete=models.CASCADE, related_name='viewed_profiles',
                               verbose_name='Кто смотрел')
    viewed = models.ForeignKey(User, on_delete=models.CASCADE, related_name='viewers', verbose_name='Кого смотрели')
    viewed_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата просмотра')

    class Meta:
        verbose_name = 'История просмотров'
        verbose_name_plural = 'История просмотров'
        ordering = ['-viewed_at']

    def __str__(self):
        return f"{self.viewer.username} просмотрел {self.viewed.username}"


class Match(models.Model):
    user1 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_as_user1',
                              verbose_name='Пользователь 1')
    user2 = models.ForeignKey(User, on_delete=models.CASCADE, related_name='matches_as_user2',
                              verbose_name='Пользователь 2')
    matched_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата совпадения')

    class Meta:
        verbose_name = 'Совпадение'
        verbose_name_plural = 'Совпадения'
        ordering = ['-matched_at']

    def __str__(self):
        return f"Match: {self.user1.username} ↔ {self.user2.username}"


class DateInvitation(models.Model):
    STATUS_CHOICES = [
        ('pending', 'Ожидает'),
        ('accepted', 'Принято'),
        ('rejected', 'Отклонено'),
    ]

    from_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='sent_invitations',
                                  verbose_name='От кого')
    to_user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='received_invitations',
                                verbose_name='Кому')
    message = models.TextField(blank=True, verbose_name='Сообщение')
    status = models.CharField(max_length=10, choices=STATUS_CHOICES, default='pending', verbose_name='Статус')
    created_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата создания')
    updated_at = models.DateTimeField(auto_now=True, verbose_name='Дата обновления')

    class Meta:
        verbose_name = 'Приглашение на свидание'
        verbose_name_plural = 'Приглашения на свидание'
        ordering = ['-created_at']

    def __str__(self):
        return f"{self.from_user.username} → {self.to_user.username}: {self.status}"
