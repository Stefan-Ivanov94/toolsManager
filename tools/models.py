from django.db import models
from polymorphic.models import PolymorphicModel



class BaseTool(PolymorphicModel):
    brand_name = models.CharField(
        max_length=25,
        unique=True
    )
    brand_logo = models.URLField()
    tool_model = models.CharField(
        max_length=15,
    )
    description = models.TextField(
        blank=True,
        null=True,
    )


    class Meta:
        abstract = True


class EnginePoweredTool(BaseTool):
    engine_displacement = models.PositiveIntegerField(
        help_text='Engine displacement in cubic centimeters(cc).',
    )
    fuel_tank_volume = models.DecimalField(
        max_digits=3,
        decimal_places=2,
    )
    max_run_hours = models.PositiveIntegerField(
        default=25,
        help_text='Recommended maximum working hours between oil change'
    )
    oil_volume = models.PositiveIntegerField(
        help_text='In milliliters or centiliters'
    )
    oil_lifetime = models.PositiveIntegerField(
        default=1,
    )
    owner = models.ManyToManyField(
        to='owners.Owner',
        through='common.OwnerMaintainableTool'
    )


class ElectricTool(BaseTool):
    is_cordless = models.BooleanField(
        default=False,
    )
    owner = models.ManyToManyField(
        to='owners.Owner',
        through='common.OwnerTool'
    )
