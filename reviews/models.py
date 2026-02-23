from django.contrib.contenttypes.fields import GenericForeignKey
from django.contrib.contenttypes.models import ContentType
from django.core.validators import MinLengthValidator
from django.db import models

class Review(models.Model):
    author = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE, # This can be done better
        related_name='author_reviews'
    )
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
    content_type = models.ForeignKey(ContentType, on_delete=models.DO_NOTHING)
    object_id = models.PositiveIntegerField()
    content_object = GenericForeignKey('content_type', 'object_id')
