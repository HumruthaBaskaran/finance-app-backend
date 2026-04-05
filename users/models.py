from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Roles(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        ANALYST = "ANALYST", "Analyst"
        VIEWER = "VIEWER", "Viewer"

    role = models.CharField(
        max_length=10,
        choices=Roles.choices,
        default=Roles.VIEWER
    )

    is_active = models.BooleanField(default=True)

    def __str__(self):
        return self.username