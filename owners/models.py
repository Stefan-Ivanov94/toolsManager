from django.db import models

class Owner(models.Model):
    name = models.CharField(
        max_length=20,
    )
    phone_number = models.CharField(
        max_length=10,
        unique=True,
    )
    tools = models.ManyToManyField(
        'tools.HandTool',
        through="tools.OwnerTool",
        related_name="owners"
    )

    def __str__(self) -> str:
        return self.name
