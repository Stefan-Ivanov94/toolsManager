from django.db import models
from polymorphic.models import PolymorphicModel

class ToolBrand(models.Model):
    brand_name = models.CharField(
        max_length=25,
        unique=True
    )
    brand_logo = models.URLField()

class BaseTool(PolymorphicModel):
    brand = models.ForeignKey(
        'ToolBrand',
        on_delete=models.CASCADE,
        related_name='products',
    )
    tool_model = models.CharField(
        max_length=15,
    )
    description = models.TextField(
        blank=True,
        null=True,
    )
    owner = models.ManyToManyField(
        to='owners.Owner',
        through='OwnerTool'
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

    class Meta:
        abstract = True


class ElectricTool(BaseTool):
    is_cordless = models.BooleanField(
        default=False,
    )

class TwoStrokeEngineTool(EnginePoweredTool):
    oil_to_fuel_ratio = models.CharField(
        max_length=10,
        help_text='Milliliters of oil per liter of gasoline.'
    )


class FourStrokeEngineTool(EnginePoweredTool):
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
