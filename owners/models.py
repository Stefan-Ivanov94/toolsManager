from django.db import models

class Owner(models.Model):
    name = models.CharField(
        max_length=20,
    )
    phone_number = models.CharField(
        max_length=10,
        unique=True,
    )

    def __str__(self) -> str:
        return self.name
