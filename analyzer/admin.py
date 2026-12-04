from django.contrib import admin
from .models import Appliance, MonthlyUsage, ActivityLog

admin.site.register(Appliance)
admin.site.register(MonthlyUsage)
admin.site.register(ActivityLog)