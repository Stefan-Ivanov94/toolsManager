from django.db import models

class Owner(models.Model):
    name = models.CharField(
        max_length=30,
    )
    email = models.EmailField(
        unique=True
    )

    def __str__(self) -> str:
        return self.name