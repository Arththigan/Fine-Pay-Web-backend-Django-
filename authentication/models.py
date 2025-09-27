from django.contrib.auth.models import AbstractUser
from django.db import models

class CustomUser(AbstractUser):
    ROLE_CHOICES = (
        ('User', 'User'),
        ('Police', 'Police'),
        ('Admin', 'Admin'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='User')
    license_or_nic = models.CharField(max_length=50, blank=True, null=True)

    def __str__(self):
        return self.username
