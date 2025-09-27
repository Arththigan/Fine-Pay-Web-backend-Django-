from django.db import models
from django.conf import settings

class Fine(models.Model):
    nic = models.CharField(max_length=20, blank=True, null=True)
    license_no = models.CharField(max_length=30, blank=True, null=True)
    vehicle_number = models.CharField(max_length=50)
    vehicle_type = models.CharField(max_length=50)
    violation_type = models.CharField(max_length=100)
    fine_amount = models.DecimalField(max_digits=10, decimal_places=2)
    violation_date = models.DateField()
    created_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.SET_NULL,
        null=True,
        blank=True,
        related_name='fines'
    )
    paid = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.vehicle_number} - {self.violation_type}"

