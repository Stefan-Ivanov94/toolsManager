from django.core.validators import MinLengthValidator
from django.db import models

class Review(models.Model):
    author = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE, # This can be done better
        related_name='author_reviews'
    )
   # tool = models.ForeignKey(
   #     'BaseTool',
   #     on_delete=models.CASCADE,
   #     related_name='reviews'
   # )
    title = models.CharField(
        max_length=25,
        validators=[
            MinLengthValidator(
                limit_value=5,
                message='Title should be at least five letters long.'
            )
        ]
    )
    body = models.TextField()
    created_at = models.DateTimeField(
        auto_now_add=True
    )
