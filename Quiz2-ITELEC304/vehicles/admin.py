from django.contrib import admin

from .models import Car, Motorcycle, Vehicle


admin.site.register(Vehicle)
admin.site.register(Car)
admin.site.register(Motorcycle)
