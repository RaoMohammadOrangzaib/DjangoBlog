from .models import Category
from aboutlinks.models import Link


def get_categories(request):
    categories = Category.objects.all()
    return dict(categories=categories)


def get_links(request):
    links = Link.objects.all()
    return dict(links=links)
