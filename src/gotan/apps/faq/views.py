from django.utils.translation import gettext_lazy as _
from generic_chooser.views import ModelChooserViewSet

from gotan.apps.faq.models import Category


class CategoryChooserViewSet(ModelChooserViewSet):
    icon = 'user'
    model = Category
    page_title = _("Choose a category")
    per_page = 10
    order_by = 'title'
    fields = ['title']
