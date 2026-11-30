from django.contrib import admin
from .models import WarehouseLocation,Pallet,Shuttle,OccupancyHistory


@admin.register(WarehouseLocation)
class WarehouseLocationAdmin(admin.ModelAdmin):
    list_display = ('location_code','is_transfer_point')
    list_filter = ('is_transfer_point',)
    search_fields = ('location_code',)


@admin.register(Pallet)
class PalletAdmin(admin.ModelAdmin):
    list_display = (
        'pallet_number',
        'barcode',
        'product_name',
        'quantity',
        'location'
    )

    search_fields = ('pallet_number', 'barcode', 'product_name')

admin.site.register(Shuttle) 
admin.site.register(OccupancyHistory)