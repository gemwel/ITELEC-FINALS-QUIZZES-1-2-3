from django.db import models


def format_price(price):
    return f"{price:.2f}".rstrip("0").rstrip(".")


class Vehicle(models.Model):
    brand = models.CharField(max_length=100)
    price = models.FloatField()

    def vehicle_info(self):
        return f"{self.brand} costs {format_price(self.price)}"

    def __str__(self):
        return self.vehicle_info()


class Car(Vehicle):
    doors = models.PositiveIntegerField()

    def vehicle_info(self):
        return (
            f"{self.brand} Car with {self.doors} doors "
            f"costs {format_price(self.price)}"
        )


class Motorcycle(Vehicle):
    helmet_included = models.BooleanField(default=False)

    def vehicle_info(self):
        return f"{self.brand} Motorcycle costs {format_price(self.price)}"
