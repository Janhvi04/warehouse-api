
from django.core.management.base import BaseCommand
from warehouse.models import WarehouseLocation


class Command(BaseCommand):
    help = "Generate all 25 warehouse locations"

    def handle(self, *args, **kwargs):
        for row in range(1, 6):
            for col in range(1, 6):
                location_code = f"{chr(64 + row)}{col}"

                WarehouseLocation.objects.get_or_create(
                    location_code=location_code,
                    defaults={
                        "is_transfer_point": location_code == "A1"
                    }
                )

        self.stdout.write(
            self.style.SUCCESS("25 warehouse locations are ready!")
        )
