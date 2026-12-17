from django.http import HttpResponseRedirect
from django.shortcuts import get_object_or_404
from django.views.generic import DetailView, ListView

from .models import Category, ProductItem


class CategoryList(ListView):
    model = Category
    template_name = 'gotan/products/category_list.html'


class ProductList(ListView):
    template_name = 'gotan/products/product_list.html'

    def get(self, *args, **kwargs):
        self.category = get_object_or_404(Category, slug=self.kwargs['category_slug'])
        if self.category.external_link:
            return HttpResponseRedirect(self.category.external_link)
        return super().get(*args, **kwargs)

    def get_context_data(self, *args, **kwargs):
        ctx = super().get_context_data(*args, **kwargs)
        ctx['category'] = self.category
        return ctx

    def get_queryset(self):
        return self.category.get_product_items_filtered(
            theme=self.parent_page.theme,
        )


class ProductDetail(DetailView):
    model = ProductItem
    template_name = 'gotan/products/product_detail.html'

    def get_object(self):
        language_code = self.parent_page.locale.language_code
        items = ProductItem.objects.filter(**{f'available_for_language_{language_code}': True})
        return items.filter(
            slug=self.kwargs['slug'],
        ).first()

    def get_context_data(self, *args, **kwargs):
        ctx = super().get_context_data(*args, **kwargs)

        product = ctx['productitem'].product
        nutrion_lines = product.nutrion_lines
        ctx = {'product': product, 'nutrions': {obj.nutrion_type.key: obj for obj in nutrion_lines.all()}}
        return ctx
