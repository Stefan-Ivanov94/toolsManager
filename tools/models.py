from django.core.exceptions import ValidationError
from django.db import models
from polymorphic.models import PolymorphicModel

import datetime

from django.utils.text import slugify


class AbstractTool(PolymorphicModel):
    brand_name = models.CharField(
        max_length=20,
        unique=True
    )
    brand_logo = models.URLField(
        blank=True,
        null=True,
    )
    tool_model = models.CharField(
        max_length=15,
    )
    description = models.TextField(
        blank=True,
        null=True,
    )
    slug = models.SlugField(
        max_length=36,
        blank=True,
    )

    class Meta:
        abstract = True

    def __str__(self) -> str:
        return f'{self.brand_name} {self.tool_model}'

    def save(self, *args, **kwargs) -> None:
        if not self.slug:
            self.slug = slugify(self.brand_name + ' ' + self.tool_model)

        super(AbstractTool, self).save(*args, **kwargs)


class HandTool(AbstractTool):
    pass

class ElectricTool(HandTool):
    is_cordless = models.BooleanField(
        default=True,
    )
    power_in_wats = models.PositiveIntegerField(
        default=0,
        help_text='Tool power in wats.'
    )

class EngineTool(HandTool):
    horse_power = models.PositiveIntegerField(
        help_text='Engine horse power.'
    )
    engine_displacement = models.PositiveIntegerField(
        help_text='Engine displacement in cubic centimeters (c.c.)'
    )
    fuel_tank_volume = models.DecimalField(
        max_digits=4,
        decimal_places=2,
        help_text='Fuel tank volume in liters.'
    )
    oil_lifetime = models.PositiveSmallIntegerField(
        blank=True,
        default=1,
        help_text='Maximum recommended oil storage time (in years)'
    )
    work_time_per_oil_change = models.DurationField(
        default=datetime.timedelta(hours=25),
        help_text='Maximum engine working hours before oil change.',
    )


class OwnerTool(models.Model):
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='owner_tools_links'
    )
    tool = models.ForeignKey(
        'HandTool',
        on_delete=models.CASCADE,
    )

    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.PROTECT,
        related_name='contained_tools'
    )

    last_oil_change = models.DateField(
        auto_now_add=True,
        blank=True,
        null=True,
    )
    work_time_since_oil_change = models.DurationField(
        default=datetime.timedelta(hours=0, minutes=0),
        blank=True,
        null=True,
    )

    def __str__(self) -> str:
        return f'{self.tool} in {self.location}'

    def clean(self):

        if isinstance(self.tool, EngineTool):
            if self.last_oil_change is None or self.work_time_since_oil_change is None:
                raise ValidationError(
                    "Engine tool requires last oil change date and engine run time singe last oil change."
                )
        else:
            if self.last_oil_change is not None or self.work_time_since_oil_change is not None:
                raise ValidationError(
                    "Only Engine tool requires data regarding oil."
                )
