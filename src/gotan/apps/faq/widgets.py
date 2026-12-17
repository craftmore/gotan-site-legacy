from django.urls import reverse
from django.utils.translation import gettext_lazy as _
from generic_chooser.widgets import AdminChooser

from gotan.apps.faq.models import Category


class CategoryChooser(AdminChooser):
    choose_one_text = _('Choose a category')
    choose_another_text = _('Choose another category')

    model = Category
    choose_modal_url_name = 'category_chooser:choose'

    def get_edit_item_url(self, item):
        return reverse('faq-category:edit', args=(item.pk,))
