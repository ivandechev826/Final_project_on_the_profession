from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):
    GENDER_CHOICES = [
        ('M', 'Мужской'),
        ('F', 'Женский'),]

    STATUS_CHOICES = [
        ('searching', 'В поиске'),
        ('busy', 'Занят'),
        ('complicated', 'Всё сложно'),]

    username = models.CharField(max_length=150, unique=True)
    email = models.EmailField(unique=True)
    first_name = models.CharField(max_length=50, verbose_name='Имя')
    last_name = models.CharField(max_length=50, verbose_name='Фамилия')
    middle_name = models.CharField(max_length=50, blank=True, verbose_name='Отчество')
    gender = models.CharField(max_length=1, choices=GENDER_CHOICES, blank=True, null=True,verbose_name='Пол')
    age = models.PositiveIntegerField(blank=True, null=True, verbose_name='Возраст')
    city = models.CharField(max_length=100, blank=True, verbose_name='Город')
    hobbies = models.TextField(blank=True, verbose_name='Увлечения')
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='searching', verbose_name='Статус')
    likes_count = models.PositiveIntegerField(default=0, verbose_name='Количество лайков')
    is_profile_public = models.BooleanField(default=True, verbose_name='Публичный профиль')

    USERNAME_FIELD = 'email'
    REQUIRED_FIELDS = ['username', 'first_name', 'last_name']

    class Meta:
        verbose_name = 'Пользователь'
        verbose_name_plural = 'Пользователи'

    def __str__(self):
        return f"{self.first_name} {self.last_name}"


class Photo(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name='photos', verbose_name='Пользователь')
    image = models.ImageField(upload_to='photos/', verbose_name='Фото')
    is_main = models.BooleanField(default=False, verbose_name='Главное фото')
    uploaded_at = models.DateTimeField(auto_now_add=True, verbose_name='Дата загрузки')

    class Meta:
        verbose_name = 'Фотография'
        verbose_name_plural = 'Фотографии'
        ordering = ['-is_main', '-uploaded_at']

    def __str__(self):
        return f"Фото {self.user.username}"

    def delete(self, *args, **kwargs):
        if self.image:
            self.image.delete(save=False)
        super().delete(*args, **kwargs)