from django.core.management.base import BaseCommand
from catalog.scraper import run_all

class Command(BaseCommand):
    help = "Scrape all configured sites and store products"

    def add_arguments(self, parser):
        parser.add_argument("--max", type=int, default=12, help="Max items per site")

    def handle(self, *args, **options):
        max_items = options["max"]
        total = run_all(max_items_per_site=max_items)
        self.stdout.write(self.style.SUCCESS(f"Scraped total {total} product(s)."))
