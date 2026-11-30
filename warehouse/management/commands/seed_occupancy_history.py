
from django.core.management.base import BaseCommand
from django.utils import timezone
from datetime import timedelta

from warehouse.models import OccupancyHistory


class Command(BaseCommand):
    help = "Generate 7 days of sample occupancy history"

    def handle(self, *args, **kwargs):

        today = timezone.localdate()

        # Sample occupied counts for the last 7 days
        occupied_values = [5, 7, 6, 9, 8, 10, 8]

        for days_ago, occupied in enumerate(occupied_values[::-1]):

            record_date = today - timedelta(days=days_ago)
            free = 24 - occupied

            OccupancyHistory.objects.update_or_create(
                date=record_date,
                defaults={
                    'occupied_count': occupied,
                    'free_count': free,
                }
            )

        self.stdout.write(
            self.style.SUCCESS(
                "Successfully generated 7 days of occupancy history."
            )
        )
