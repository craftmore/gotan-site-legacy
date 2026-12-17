from django import forms
from django.db.models import CharField, F, Value
from django.utils.translation import gettext_lazy as _
from wagtail.contrib.search_promotions.models import Query
from wagtail.search.backends import get_search_backend

from gotan.apps.cms.models import HomePage
from gotan.apps.faq.models import FaqItem
from gotan.apps.products.models import Product
from gotan.apps.recipes.models import RecipeDetail


class SearchForm(forms.Form):
    q = forms.CharField()

    def __init__(self, *args, **kwargs):
        self.query = kwargs.pop('q')
        self.search_backend = get_search_backend()
        super().__init__(*args, **kwargs)

        if self.query:
            Query.get(self.query).add_hit()
            self.fields['q'].initial = self.query

    def get_results(self, parent_page):
        home = parent_page.get_ancestors(inclusive=True).live().type(HomePage).first()

        return [
            *self.search_pages(home),
            *self.search_recipes(home),
            *self.search_faq(),
            *self.search_products(),
        ]

    def search_pages(self, home):
        pages = (
            home.get_descendants(inclusive=True)
            .live()
            .annotate(type=Value(_('Page'), output_field=CharField()))
            .not_type(RecipeDetail)
        )
        return self.search_backend.search(self.query, pages).results()

    def search_recipes(self, home):
        pages = (
            home.get_descendants(inclusive=True)
            .live()
            .annotate(type=Value(_('Recipe'), output_field=CharField()))
            .type(RecipeDetail)
        )
        return self.search_backend.search(self.query, pages).results()

    def search_products(self):
        products = Product.objects.all()
        return self.search_backend.search(self.query, products).results()

    def search_faq(self):
        faq = FaqItem.objects.annotate(title=F('question'), type=Value(_('Faq item'), output_field=CharField()))
        return self.search_backend.search(self.query, faq).results()
