
import os
from datetime import timedelta

from django.core.management.base import BaseCommand, CommandError
from django.db import transaction
from django.utils import timezone

from accounts.models import CustomUser
from warehouse.models import (
    WarehouseLocation,
    Pallet,
    Shuttle,
    OccupancyHistory,
)


class Command(BaseCommand):
    help = "Create demo users and sample warehouse data"

    @transaction.atomic
    def handle(self, *args, **kwargs):

        # Read demo passwords from environment variables
        demo_users = [
            {
                "username": os.environ.get("EVAL_ADMIN_USERNAME", "demo_admin"),
                "password": os.environ.get("EVAL_ADMIN_PASSWORD"),
                "role": "admin",
            },
            {
                "username": os.environ.get("EVAL_AUDITOR_USERNAME", "demo_auditor"),
                "password": os.environ.get("EVAL_AUDITOR_PASSWORD"),
                "role": "auditor",
            },
            {
                "username": os.environ.get("EVAL_TECHNICIAN_USERNAME", "demo_technician"),
                "password": os.environ.get("EVAL_TECHNICIAN_PASSWORD"),
                "role": "technician",
            },
        ]

        for user_data in demo_users:
            if not user_data["password"]:
                raise CommandError(
                    f"Set EVAL_{user_data['role'].upper()}_PASSWORD "
                    "before running seed_demo."
                )

            user, created = CustomUser.objects.get_or_create(
                username=user_data["username"],
                defaults={
                    "role": user_data["role"],
                    "email": f"{user_data['username']}@example.com",
                },
            )

            user.role = user_data["role"]
            user.set_password(user_data["password"])
            user.save()

            action = "Created" if created else "Updated"
            self.stdout.write(f"{action} user: {user.username}")

        # Create 25 warehouse locations
        for row in range(1, 6):
            for col in range(1, 6):
                location_code = f"{chr(64 + row)}{col}"

                WarehouseLocation.objects.get_or_create(
                    location_code=location_code,
                    defaults={
                        "is_transfer_point": location_code == "A1"
                    },
                )

        self.stdout.write("Warehouse locations are ready.")

        # Create sample pallets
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
                    "barcode": barcode,
                    "product_name": product,
                    "quantity": quantity,
                    "location": location,
                },
            )

        self.stdout.write("Sample pallets are ready.")

        # Create shuttle
        Shuttle.objects.update_or_create(
            shuttle_id="SH-001",
            defaults={
                "status": "idle",
                "battery_percentage": 85,
            },
        )

        self.stdout.write("Shuttle SH-001 is ready.")

        # Create 7 days of occupancy history
        today = timezone.localdate()
        occupied_values = [5, 7, 6, 9, 8, 10, 8]

        for days_ago, occupied in enumerate(occupied_values[::-1]):
            record_date = today - timedelta(days=days_ago)

            OccupancyHistory.objects.update_or_create(
                date=record_date,
                defaults={
                    "occupied_count": occupied,
                    "free_count": 24 - occupied,
                },
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Demo data created successfully!"
            )
        )
