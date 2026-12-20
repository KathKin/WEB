from django.contrib import admin
from .models import Studio, StudioHall, Equipment, Booking, Profile

# Register your models here.

@admin.register(Studio)
class StudioAdmin(admin.ModelAdmin):
    pass

@admin.register(StudioHall)
class StudioHallAdmin(admin.ModelAdmin):
    pass

@admin.register(Equipment)
class EquipmentAdmin(admin.ModelAdmin):
    pass

@admin.register(Booking)
class BookingAdmin(admin.ModelAdmin):
    pass

@admin.register(Profile)
class ProfileAdmin(admin.ModelAdmin):
    def has_add_permission(self, request):
        return False