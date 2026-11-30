from rest_framework.generics import ListAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
from rest_framework.permissions import IsAuthenticated

from .permissions import IsAdminOrTechnician
from .models import WarehouseLocation,Pallet,Shuttle,OccupancyHistory
from .serializers import WarehouseLocationSerializer,LoadPalletRequestSerializer,UnloadPalletRequestSerializer,ShuttleSerializer,OccupancyHistorySerializer




class WarehouseLocationListView(ListAPIView):
    queryset = WarehouseLocation.objects.all().order_by('location_code')
    serializer_class = WarehouseLocationSerializer
    permission_classes = [IsAuthenticated]


class LoadPalletView(APIView):
    permission_classes=[IsAuthenticated,IsAdminOrTechnician]

    def post(self, request):
        serializer = LoadPalletRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.errors,
                status=status.HTTP_400_BAD_REQUEST
            )
        data = serializer.validated_data

        try:
            location= WarehouseLocation.objects.get(
                location_code=data['location_code']
            )
        except WarehouseLocation.DoesNotExist:
            return Response(
                {"error":"Location not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if location.is_transfer_point:
            return Response(
                {"error":"Cannot load pallet into transfer point"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        if Pallet.objects.filter(location=location).exists():
            return Response(
                {"error":"Location is already occupied"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        pallet = Pallet.objects.create(
            pallet_number=data['pallet_number'],
            barcode=data['barcode'],
            product_name=data['product_name'],
            quantity=data['quantity'],
            location=location
        )

        return Response(
            {
                "message":"Pallet loaded successfully",
                "pallet_number":pallet.pallet_number,
                "location":location.location_code
            },
            status=status.HTTP_201_CREATED
        )
    

class UnloadPalletView(APIView):
    permission_classes = [IsAuthenticated,IsAdminOrTechnician]

    def post(self, request):

        serializer = UnloadPalletRequestSerializer(data=request.data)

        if not serializer.is_valid():
            return Response(
                serializer.error,
                status=status.HTTP_400_BAD_REQUEST
            )
        
        location_code = serializer.validated_data['location_code']

        try:
            location = WarehouseLocation.objects.get(
                location_code=location_code
            )
        except WarehouseLocation.DoesNotExist:
            return Response(
                {"error":"Location not found"},
                status=status.HTTP_404_NOT_FOUND
            )
        
        if location.is_transfer_point:
            return Response(
                {"error":"Cannot unload pallets from transfer point"},
                status=status.HTTP_400_BAD_REQUEST
            )
            
        try:
            pallet = Pallet.objects.get(location=location)
        except Pallet.DoesNotExist:
            return Response(
                {"error":"No pallet found in this location"},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        pallet.delete()

        return Response(
            {
                "message":"Pallet unloaded successfully",
                "location":location.location_code
            },
            status=status.HTTP_200_OK
        )


class ShuttleListView(ListAPIView):
    queryset = Shuttle.objects.all()
    serializer_class = ShuttleSerializer
    permission_classes = [IsAuthenticated]


class OccupancyHistoryListView(ListAPIView):
    queryset = OccupancyHistory.objects.all().order_by('date')
    serializer_class = OccupancyHistorySerializer
    permission_classes = [IsAuthenticated]
