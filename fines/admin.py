from django.contrib import admin
from .models import Fine

@admin.register(Fine)
class FineAdmin(admin.ModelAdmin):
    list_display = ('id', 'vehicle_number', 'violation_type', 'fine_amount', 'paid', 'created_by', 'created_at')
    list_filter = ('paid', 'violation_type')
    search_fields = ('nic', 'license_no', 'vehicle_number')
