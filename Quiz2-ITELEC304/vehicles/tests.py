from django.test import TestCase

from .models import Car, Motorcycle


class VehicleModelTests(TestCase):
    def test_vehicle_info_uses_overridden_methods_polymorphically(self):
        vehicles = [
            Car.objects.create(brand="Toyota", price=500000, doors=4),
            Motorcycle.objects.create(
                brand="Honda",
                price=120000,
                helmet_included=True,
            ),
        ]

        vehicle_infos = [vehicle.vehicle_info() for vehicle in vehicles]

        self.assertEqual(
            vehicle_infos,
            [
                "Toyota Car with 4 doors costs 500000",
                "Honda Motorcycle costs 120000",
            ],
        )
