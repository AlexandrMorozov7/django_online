from django.shortcuts import render, get_object_or_404, redirect
from django.http import JsonResponse
from .models import Product

def get_cart(request):
    """Получаем корзину из сессии"""
    return request.session.get('cart', {})

def save_cart(request, cart):
    """Сохраняем корзину в сессию"""
    request.session['cart'] = cart
    request.session.modified = True

def product_list(request):
    """Страница каталога товаров"""
    products = Product.objects.filter(is_available=True)
    return render(request, 'store/product_list.html', {'products': products})

def product_detail(request, product_id):
    """Страница карточки товара"""
    product = get_object_or_404(Product, id=product_id, is_available=True)
    return render(request, 'store/product_detail.html', {'product': product})

def cart_view(request):
    """Страница корзины с расчетом общей стоимости"""
    cart = get_cart(request)
    cart_items = []
    total_price = 0
    
    # Получаем товары из корзины и считаем общую стоимость
    for product_id, item_data in cart.items():
        try:
            product = Product.objects.get(id=product_id, is_available=True)
            quantity = item_data['quantity']
            item_total = product.price * quantity
            
            cart_items.append({
                'product': product,
                'quantity': quantity,
                'total_price': item_total
            })
            
            total_price += item_total
        except Product.DoesNotExist:
            # Если товар удален или недоступен, пропускаем
            continue
    
    context = {
        'cart_items': cart_items,
        'total_price': total_price
    }
    return render(request, 'store/cart.html', context)

def add_to_cart(request, product_id):
    """Добавление товара в корзину"""
    product = get_object_or_404(Product, id=product_id, is_available=True)
    cart = get_cart(request)
    
    # Добавляем товар в корзину
    if str(product_id) in cart:
        cart[str(product_id)]['quantity'] += 1
    else:
        cart[str(product_id)] = {'quantity': 1}
    
    save_cart(request, cart)
    
    # Перенаправляем обратно на предыдущую страницу
    return redirect(request.META.get('HTTP_REFERER', 'product_list'))

def remove_from_cart(request, product_id):
    """Удаление товара из корзины"""
    cart = get_cart(request)
    
    if str(product_id) in cart:
        del cart[str(product_id)]
        save_cart(request, cart)
    
    return redirect('cart_view')

def update_cart_quantity(request, product_id):
    """Обновление количества товара в корзине"""
    if request.method == 'POST':
        quantity = int(request.POST.get('quantity', 1))
        cart = get_cart(request)
        
        if quantity > 0:
            cart[str(product_id)] = {'quantity': quantity}
        else:
            # Если количество 0, удаляем товар
            if str(product_id) in cart:
                del cart[str(product_id)]
        
        save_cart(request, cart)
    
    return redirect('cart_view')