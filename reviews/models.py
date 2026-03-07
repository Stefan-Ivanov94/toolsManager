from django.core.validators import MinLengthValidator, MinValueValidator, MaxValueValidator
from django.db import models

class Review(models.Model):
    author = models.ForeignKey(
        'owners.Owner',
        on_delete=models.SET_NULL,
        null=True,
        related_name='owner_reviews'
    )
    tool = models.ForeignKey(
        'tools.HandTool',
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    title = models.CharField(
        max_length=20,
        validators=[
            MinLengthValidator(
                4,
                message='Title must be at least four letters long.')
        ]
    )
    body = models.TextField()
    rating = models.DecimalField(
        max_digits=3,
        decimal_places=2,
        validators=[
            MinValueValidator(
                0.0, message='Rating can not be negative.'
            ),
            MaxValueValidator(
                5.0, message='5 is the maximum rating.'
            )
        ]
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
    )
    updated_at = models.DateTimeField(
        auto_now=True,
    )

    def __str__(self) -> str:
        return f'{self.title} by {self.author}'
