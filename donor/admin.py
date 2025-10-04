from django.contrib import admin
from .models import Donation, Request

@admin.register(Donation)
class DonationAdmin(admin.ModelAdmin):
    list_display = ('donor', 'blood_group', 'quantity', 'location', 'status', 'created_at')
    list_filter = ('status', 'blood_group')

@admin.register(Request)
class RequestAdmin(admin.ModelAdmin):
    list_display = ('requester', 'blood_group', 'quantity', 'location', 'status', 'created_at')
    list_filter = ('status', 'blood_group')

