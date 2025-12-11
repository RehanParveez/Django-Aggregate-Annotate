from django.shortcuts import render
from django.db.models import Sum, Max, Min, Avg, Count
from django.views.generic import TemplateView
from practice.models import Products, Category, Tag
# from practice.models import Author, Book

# Create your views here.

# creting author

# DanielKahnemann = Author.objects.create(name='DanielKahnemann')
# YuvalNoahHarari = Author.objects.create(name='YuvalNoahHarari')


# creating book samples

# Book.objects.create(title='Thinking Fast and Slow', author=DanielKahnemann, price=1000, published_date='2025-12-11')
# Book.objects.create(title='The Sapiens', author=YuvalNoahHarari, price=1500, published_date='2025-12-12')
# Book.objects.create(title='Nexus', author=YuvalNoahHarari, price=2000, published_date='2025-12-13')
# Book.objects.create(title='Attention and Effort', author=DanielKahnemann, price=1500, published_date='2025-12-14')

# crux = Book.objects.aggregate(
#     total_books = Count('name'),
#     avg_books = Avg('price'),
#     total_price = Max('price'),
# )
# print(crux)

# author_summary = Author.objects.annotate(
#     total_books = Count('book'),
#     avg_price = Avg('book__price')
# )
# for author in author_summary:
#     print(f'{author.name} {author.total_books}, {author.avg_price}')
    
    

class PracticeView(TemplateView):
    template_name = 'practice/practice.html'
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        
        context['products_with_category'] = Products.objects.select_related('category')
        context['products_with_tags'] = Products.objects.prefetch_related('tags')
        
        context['total_price'] = Products.objects.aggregate(Sum('price'))['price__sum']
        context['avg_price'] = Products.objects.aggregate(Avg('price'))['price__avg']
        context['max_price'] = Products.objects.aggregate(Max('price'))['price__max']
        context['min_price'] = Products.objects.aggregate(Min('price'))['price__min']
        context['total_products'] = Products.objects.aggregate(Count('name'))['name__count']
        
        context['category_counts'] = Category.objects.annotate(
            product_count = Count('products')
        )
        
        return context
        
 



