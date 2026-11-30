from rest_framework import serializers
from .models import WarehouseLocation,Pallet,Shuttle,OccupancyHistory


class PalletSerializer(serializers.ModelSerializer):

    class Meta:
        model=Pallet
        fields = [
            'id',
            'pallet_number',
            'barcode',
            'product_name',
            'quantity',
        ]

class WarehouseLocationSerializer(serializers.ModelSerializer):

    occupied = serializers.SerializerMethodField()
    pallet = PalletSerializer(read_only=True)

    class Meta:
        model = WarehouseLocation
        fields = [
            'id',
            'location_code',
            'is_transfer_point',
            'occupied',
            'pallet',
        ]

    def get_occupied(self,obj):
        return hasattr(obj, 'pallet')
    


class LoadPalletRequestSerializer(serializers.Serializer):
    location_code=serializers.CharField(max_length=2)
    pallet_number=serializers.CharField(max_length=50)
    barcode=serializers.CharField(max_length=100)
    product_name=serializers.CharField(max_length=200)
    quantity=serializers.IntegerField(min_value=1)


    def validate_pallet_number(self, value):
        if Pallet.objects.filter(pallet_number=value).exists():
            raise serializers.ValidationError(
                "This pallet number already exists."
            )
        return value
    
    def validate_barcode(self, value):
        if Pallet.objects.filter(barcode=value).exists():
            raise serializers.ValidationError(
                "This barcode already exists."
            )
        return value
    
class UnloadPalletRequestSerializer(serializers.Serializer):
    location_code = serializers.CharField(max_length=2)


class ShuttleSerializer(serializers.ModelSerializer):

    class Meta:
        model=Shuttle
        fields = [
            'id',
            'shuttle_id',
            'status',
            'battery_percentage'
        ]

class OccupancyHistorySerializer(serializers.ModelSerializer):

    class Meta:
        model = OccupancyHistory
        fields = [
            'id',
            'date',
            'occupied_count',
            'free_count'
        ]