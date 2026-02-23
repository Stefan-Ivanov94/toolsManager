from django.contrib import admin

from tools.models import ElectricTool, EnginePoweredTool


@admin.register(ElectricTool)
class ElectricToolAdmin(admin.ModelAdmin):
    list_display = ['brand_name', 'tool_model']

@admin.register(EnginePoweredTool)
class EnginePoweredToolAdmin(admin.ModelAdmin):
    list_display = ['brand_name', 'tool_model']
