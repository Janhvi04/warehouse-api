from django.db import models


class WarehouseLocation(models.Model):
    location_code = models.CharField(max_length=2, unique=True)
    is_transfer_point = models.BooleanField(default=False)

    def __str__(self):
        return self.location_code
    
class Pallet(models.Model):
    pallet_number = models.CharField(max_length=50, unique=True)
    barcode = models.CharField(max_length=100, unique=True)
    product_name = models.CharField(max_length=200)
    quantity =models.PositiveIntegerField()

    location = models.OneToOneField(
        WarehouseLocation,
        on_delete=models.PROTECT,
        related_name='pallet'
    )

    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.pallet_number
    

class Shuttle(models.Model):

    STATUS_CHOICES=[
        ('idle', 'Idle'),
        ('moving', 'Moving'),
        ('loading', 'Loading'),
        ('unloading', 'Unloading'),
        ('maintenance', 'Maintenance'),
    ]

    shuttle_id = models.CharField(max_length=50, unique=True)
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='idle'
    )
    battery_percentage = models.PositiveIntegerField(default=100)

    def __str__(self):
        return self.shuttle_id
    

class OccupancyHistory(models.Model):

    date = models.DateField(unique=True)
    occupied_count = models.PositiveIntegerField(default=0)
    free_count = models.PositiveIntegerField(default=24)

    create_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return str(self.date)