from django.contrib import admin
from .models import Appliance, MonthlyUsage

admin.site.register(Appliance)
admin.site.register(MonthlyUsage)