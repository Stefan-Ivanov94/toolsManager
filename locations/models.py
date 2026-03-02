from django.db import models

class Location(models.Model):
    name = models.CharField(
        max_length=15,
    )
    address = models.CharField(
        max_length=80,
        blank=True,
        null=True,
    )
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='locations',
    )
    details = models.TextField(
        blank=True,
        null=True,
    )

    def __str__(self) -> str:
        return self.name
