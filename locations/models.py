from django.db import models

class Location(models.Model):
    name = models.CharField(
        max_length=25,
    )
    details = models.TextField(
        blank=True,
        null=True,
    )
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='locations',
    )

    def __str__(self) -> str:
        return self.name
