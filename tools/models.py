from django.db import models

import datetime

class AbstractTool(models.Model):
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

    class Meta:
        abstract = True

    def __str__(self) -> str:
        return f'{self.brand_name} {self.tool_model}'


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
    oil_lifetime = models.PositiveIntegerField(
        blank=True,
        default=1,
        help_text='Oil is considered unfit for work after this many years.'
    )
    work_time_per_oil_change = models.TimeField(
        default=datetime.time(25,),
        help_text='Maximum engine working hours before oil change.',
    )


class OwnerTool(models.Model):
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='owned_tools'
    )
    tool = models.ForeignKey(
        HandTool,
        on_delete=models.CASCADE,
    )

    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.PROTECT,
        related_name='contained_tools'
    )

    last_oil_change = models.DateField(
        auto_now_add=True
    )
    work_time_since_oil_change = models.TimeField(
        default=datetime.time(0,0)
    )
