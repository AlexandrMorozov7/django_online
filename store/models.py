from django.db import models

class Product(models.Model):
    name = models.CharField(max_length=200, verbose_name="Название товара")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    image = models.ImageField(upload_to='products/', verbose_name="Изображение")
    is_available = models.BooleanField(default=True, verbose_name="В наличии")
    
    def __str__(self):
        return self.name
    
    class Meta:
        verbose_name = "Товар"
        verbose_name_plural = "Товары"
        

    # Модель для элемента корзины
class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
        self.total_price = product.price * quantity
    
    def to_dict(self):
        return {
            'product_id': self.product.id,
            'quantity': self.quantity
        }
    
    @classmethod
    def from_dict(cls, data, product):
        return cls(product, data['quantity'])