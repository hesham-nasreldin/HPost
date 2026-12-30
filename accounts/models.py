from django.conf import settings
from django.db import models


# Create your models here.

class Profile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="profile"
    )

    # Tag name field
    tag_name = models.CharField(
        max_length=30,
        unique=True
    )

    # Allowing users to upload there profile photos.
    profile_picture = models.ImageField(
        upload_to="profile_pictures",
        blank=True
    )

    # When the class initialized it returns the tag name.
    def __str__(self) -> str:
        return f"@{self.tag_name}"
