
from django.db import models
from django.contrib.auth.models import User


class Appliance(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        null=True,
        blank=True,
        related_name='appliances'
    )

    name = models.CharField(max_length=100)

    power_rating = models.FloatField(
        help_text="Power rating in watts"
    )

    hours_used_per_day = models.FloatField(
        help_text="Average hours used per day"
    )

    daily_energy_consumption = models.FloatField(
        help_text="Daily energy consumption in kWh",
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
class MonthlyUsage(models.Model):

    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE,
        related_name='monthly_usages'
    )

    year = models.IntegerField()

    month = models.IntegerField()

    total_units = models.FloatField()

    recorded_at = models.DateTimeField(
        auto_now_add=True
    )

    class Meta:
        unique_together = ('user', 'year', 'month')

    def __str__(self):
        return f"{self.user.username} - {self.month}/{self.year}"


class ActivityLog(models.Model):
    user = models.ForeignKey(
        User,
        on_delete=models.CASCADE
    )

    action = models.CharField(max_length=50)

    appliance_name = models.CharField(max_length=100)

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.action} - {self.appliance_name}"