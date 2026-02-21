from django.db import models
from polymorphic.models import PolymorphicModel

class OwnerTool(PolymorphicModel):
    tool = models.ForeignKey(
        'tools.BaseTool',
        on_delete=models.CASCADE,
    )
    owner = models.ForeignKey(
        'owners.Owner',
        on_delete=models.CASCADE,
    )
    location = models.ForeignKey(
        'locations.Location',
        on_delete=models.PROTECT,
    )

class OwnerMaintainableTool(OwnerTool):
    tool = models.ForeignKey(
        'tools.FourStrokeEngineTool',
        on_delete=models.CASCADE,
    )
    last_oil_change = models.DateField()
    run_time_since_oil_change = models.PositiveIntegerField()
