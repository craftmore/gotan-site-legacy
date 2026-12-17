from django.template import Library

register = Library()


@register.simple_tag(takes_context=True)
def get_product_count_for_category(context, category):
    return category.get_product_items_filtered(theme=context['parent_page'].theme).count()
