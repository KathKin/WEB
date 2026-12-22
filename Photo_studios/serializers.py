from rest_framework import serializers

from .models import Studio, StudioHall, Equipment, Booking, Profile


class StudioSerializer(serializers.ModelSerializer):
    class Meta:
        model = Studio
        fields = ['id', 'name', 'address']


class StudioHallSerializer(serializers.ModelSerializer):
    class Meta:
        model = StudioHall
        fields = ['id', 'name', 'price', 'type_service', 'studio']


class EquipmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Equipment
        fields = ['id', 'name', 'status', 'hall']


class BookingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Booking
        fields = ['id', 'hall', 'start_at', 'end_at']


class ProfileSerializer(serializers.ModelSerializer):
    class Meta:
        model = Profile
        fields = ['id', 'user', 'role']