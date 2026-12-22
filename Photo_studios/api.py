from rest_framework.viewsets import GenericViewSet
from rest_framework import mixins

from .models import Studio, StudioHall, Equipment, Booking, Profile
from .serializers import (
    StudioSerializer,
    StudioHallSerializer,
    EquipmentSerializer,
    BookingSerializer,
    ProfileSerializer
)

class StudioViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = Studio.objects.all()
    serializer_class = StudioSerializer


class StudioHallViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = StudioHall.objects.all()
    serializer_class = StudioHallSerializer


class EquipmentViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = Equipment.objects.all()
    serializer_class = EquipmentSerializer


class BookingViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer


class ProfileViewSet(
    mixins.CreateModelMixin,
    mixins.UpdateModelMixin,
    mixins.RetrieveModelMixin,
    mixins.ListModelMixin,
    mixins.DestroyModelMixin,
    GenericViewSet
):
    queryset = Profile.objects.all()
    serializer_class = ProfileSerializer