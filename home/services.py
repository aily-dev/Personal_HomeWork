
from product.models import Category, Products


def get_all_categories():
    return Category.objects.all()


def get_products_by_category(category_id):
    return Products.objects.filter(category_id=category_id)


def search_products(query):
    return Products.objects.filter(
        name__icontains=query
    )
