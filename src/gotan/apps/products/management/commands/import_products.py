from django.core.management.base import BaseCommand

from gotan.apps.products.importer import ProductImporter

# NOTE: this command is in the process of being decommissioned - the nightly cron
# trigger has already been disabled (see docker/uwsgi.ini). Products/items are now
# managed manually via the CMS. Do not re-enable the cron without first checking
# that the importer's cleanup pass still correctly preserves manually created data.


class Command(BaseCommand):
    help = 'imports products from the inRiver API (being decommissioned, see note above)'

    def handle(self, *args, **options):
        self.stdout.write("starting product import")
        importer = ProductImporter()
        importer.do_import()
        self.stdout.write("done")
