from django.db import migrations


MENU_ITEMS = [
    ("Burger McDo", 44),
    ("Chicken McDo", 99),
    ("McSpaghetti", 75),
    ("BFF Fries", 158),
    ("Coke McFloat", 57),
]


def add_mcdo_foods(apps, schema_editor):
    Product = apps.get_model("products", "Product")
    for name, price in MENU_ITEMS:
        Product.objects.update_or_create(name=name, defaults={"price": price})


def remove_mcdo_foods(apps, schema_editor):
    Product = apps.get_model("products", "Product")
    Product.objects.filter(name__in=[name for name, price in MENU_ITEMS]).delete()


class Migration(migrations.Migration):

    dependencies = [
        ("products", "0001_initial"),
    ]

    operations = [
        migrations.RunPython(add_mcdo_foods, remove_mcdo_foods),
    ]
