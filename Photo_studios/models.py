from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth.models import User

class Profile(models.Model):
    class Role(models.IntegerChoices):
        undefined = 0
        client = 1
        photographer = 2

    user = models.OneToOneField("auth.User", on_delete=models.CASCADE, null=True, blank=True)
    role = models.IntegerField("Роль", choices=Role, default=Role.undefined)
    def __str__(self):
        return self.user.username if self.user else f"Profile {self.id}"

@receiver(post_save, sender=User)
def on_user_create(sender, instance, created, *args, **kwargs):
    if created:
        Profile.objects.create(user=instance, role=Profile.Role.undefined)

# Create your models here.
from django.db import models


class Studio(models.Model):
    name = models.TextField()
    address = models.TextField()


class StudioHall(models.Model):
    name = models.TextField()
    price = models.TextField()
    type_service = models.TextField()
    studio = models.ForeignKey(Studio, on_delete=models.CASCADE)


class Equipment(models.Model):
    name = models.TextField()
    status = models.TextField()
    hall = models.ForeignKey(StudioHall, on_delete=models.CASCADE)


class Booking(models.Model):
    hall = models.ForeignKey(StudioHall, on_delete=models.CASCADE)
    start_at = models.TextField()
    end_at = models.TextField()