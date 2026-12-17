from django.core.management.base import BaseCommand, CommandError
from django.db.models import F

from gotan.apps.products.models import Category, Product


class Command(BaseCommand):
    help = 'assigns products to categories'

    def handle(self, *args, **options):
        self.stdout.write("""
        This command will assign all products to categories.
        This is ONLY meant for testing purposes
        Do you want to continue? [y/n]
        """)
        if input().upper() != 'Y':
            return

        categories = Category.objects.all()
        if categories.count() == 0:
            raise CommandError('no categories found')
        products = Product.objects.annotate(_grouping=F('pk') % categories.count())
        for i, category in enumerate(categories):
            products.filter(_grouping=i).update(category=category)
