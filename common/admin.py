from django.contrib import admin

from common.models import OwnerTool, OwnerMaintainableTool


@admin.register(OwnerTool)
class OwnerToolAdmin(admin.ModelAdmin):
    ...

@admin.register(OwnerMaintainableTool)
class OwnerMaintainableToolAdmin(admin.ModelAdmin):
    ...
