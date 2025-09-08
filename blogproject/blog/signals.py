from django.db.models.signals import post_save
from django.dispatch import receiver
from django.contrib.auth import get_user_model
from django.conf import settings

User = get_user_model()

@receiver(post_save, sender=User)
def create_user_profile(sender, instance, created, **kwargs):
    if created:
        # create a profile if you have a Profile model, otherwise you can skip or create other defaults
        Profile = getattr(settings, 'USER_PROFILE_MODEL', None)
        if Profile:
            Profile.objects.create(user=instance)
