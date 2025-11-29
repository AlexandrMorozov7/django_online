from django.core.management.base import BaseCommand
from store.models import Product

class Command(BaseCommand):
    help = 'Создает тестовые товары'

    def handle(self, *args, **options):
        products = [
            {
                'name': 'iPhone 15',
                'description': 'Новый смартфон Apple',
                'price': 99990,
                'is_available': True
            },
            {
                'name': 'Samsung Galaxy',
                'description': 'Флагманский смартфон Samsung',
                'price': 79990,
                'is_available': True
            },
            # добавьте еще товаров...
        ]
        
        for product_data in products:
            Product.objects.create(**product_data)