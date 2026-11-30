from django.core.management.base import BaseCommand
from warehouse.models import WarehouseLocation,Pallet

class Command(BaseCommand):

    def handle(self,  *args, **kwargs):

        sample_pallets = [
            ("B1", "PAL-001", "BC10001", "Laptop", 50),
            ("D2", "PAL-002", "BC10002", "Keyboard", 30),
            ("C3", "PAL-003", "BC10003", "Mouse", 40),
            ("E4", "PAL-004", "BC10004", "Monitor", 20),
            ("A5", "PAL-005", "BC10005", "Printer", 15),
            ("C2", "PAL-006", "BC10006", "Headphones", 25),
            ("D3", "PAL-007", "BC10007", "Webcam", 35),
            ("B4", "PAL-008", "BC10008", "Router", 10),
        ]

        for location_code, pallet_number, barcode, product, quantity in sample_pallets:

            location = WarehouseLocation.objects.get(
                location_code=location_code
            )

            Pallet.objects.get_or_create(
                pallet_number=pallet_number,
                defaults={
                    "barcode":barcode,
                    "product_name":product,
                    "quantity":quantity,
                    "location": location
                }
            )

            self.stdout.write(
                self.style.SUCCESS("8 sample pallets created succcessfully!")
            )