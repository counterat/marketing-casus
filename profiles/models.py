import secrets
from django.db import models


# Create your models here.
class Profile(models.Model):
    name = models.CharField(max_length=255)
    field_of_work = models.CharField(max_length=255)
    age = models.IntegerField()
    city = models.CharField(max_length=255)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    def __str__(self):
        return f"{self.name} - {self.field_of_work} - {self.age} - {self.city}"
    
    class Meta:
        ordering = ['-created_at']



class ProfileToken(models.Model):
    token = models.CharField(max_length=64, unique=True)
    profile = models.OneToOneField(Profile, on_delete=models.CASCADE)

    @staticmethod
    def create_for_profile(profile):
        token = secrets.token_hex(32)
        return ProfileToken.objects.create(token=token, profile=profile)