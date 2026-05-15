

# модуль 12
from django.contrib.auth.models import User
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.utils.translation import gettext_lazy as _

# 1. Функция: куда именно класть файл
def user_avatar_path(instance, filename):
    return f"profiles/user_{instance.user.id}/avatars/{filename}"

# 2. Сама модель профиля
class Profile(models.Model):
    user = models.OneToOneField(User, on_delete=models.CASCADE, related_name="profile")
    avatar = models.ImageField(null=True, blank=True, upload_to=user_avatar_path)

    # модуль 13
    class Meta:
        verbose_name = _("profile")
        verbose_name_plural = _("profiles")

# 3. СИГНАЛЫ (вставляй прямо тут, под моделью)
@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created: # Если юзер только что создался
        Profile.objects.create(user=instance) # Создаем ему пустой профиль

