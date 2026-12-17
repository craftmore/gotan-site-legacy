from django.utils.functional import cached_property
from django.utils.translation import gettext_lazy as _
from wagtail import blocks

from gotan.apps.faq.models import Category, FaqItem


class CategoryChooserBlock(blocks.ChooserBlock):
    target_model = Category

    @cached_property
    def widget(self):
        from gotan.apps.faq.widgets import CategoryChooser

        return CategoryChooser()


class FaqBlockValue(blocks.StructValue):
    @property
    def category_title(self):
        return self.get('title') or self.get('category').title


class FaqBlock(blocks.StructBlock):
    title = blocks.CharBlock(required=False, help_text=_("leave empty to use the category name instead"))
    category = CategoryChooserBlock()

    def get_context(self, value, parent_context=None):
        ctx = super().get_context(value, parent_context)
        category = value['category']
        if category:
            ctx['items'] = FaqItem.objects.filter(category=category)
        else:
            ctx['items'] = FaqItem.objects.all()
        return ctx

    class Meta:
        value_class = FaqBlockValue
        template = 'gotan/faq/blocks/faq_block.html'
        icon = 'help'
        label = _("FAQ")
