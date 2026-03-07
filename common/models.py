from django.db import models
from polymorphic.models import PolymorphicModel



class OwnerTool(models.Model):
    tool = models.ForeignKey(
        'tools.ElectricTool',
        on_delete=models.CASCADE,
    )
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='electric_tools',
    )
    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.RESTRICT,
        related_name='electric_tools_present',
    )


class OwnerMaintainableTool(models.Model):
    tool = models.ForeignKey(
        'tools.EnginePoweredTool',
        on_delete=models.CASCADE,
    )
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
        related_name='engine_tools',
    )
    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.RESTRICT,
        related_name='engine_tools_present',
    )
    last_oil_change = models.DateField()
    run_time_since_oil_change = models.PositiveIntegerField()
