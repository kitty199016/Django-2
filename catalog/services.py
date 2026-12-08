from django.core.cache import cache
from django.conf import settings
from catalog.models import Product


def get_products_by_category(category_id):
    """
    Возвращает список продуктов указанной категории.
    Использует низкоуровневое кеширование по ключу category_{id}.
    """
    if not settings.CACHE_ENABLED:
        return Product.objects.filter(category_id=category_id)

    key = f'category_{category_id}'
    products = cache.get(key)

    if products is not None:
        return products

    products = list(Product.objects.filter(category_id=category_id))
    cache.set(key, products, 60 * 15)  # TTL: 15 минут (900 секунд)
    return products
