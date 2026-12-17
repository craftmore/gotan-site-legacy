from django.template import Library

from gotan.apps.cms.models import Ingredient

register = Library()


@register.simple_tag(takes_context=True)
def replace_url_param(context, param_name, param_value):
    """Used to replace URL GET parameters."""
    request = context.get('request')

    if not request:
        return ''

    params = request.GET.copy()
    params[param_name] = param_value
    return f'{request.path}?{params.urlencode()}'


@register.inclusion_tag('gotan/cms/templatetags/ingredient.html', takes_context=True)
def render_ingredient(context, *args, **kwargs):
    request = context.get('request')
    if not request:
        return ''

    if not getattr(request, 'randomized_ingredients', []):
        request.randomized_ingredients = list(Ingredient.objects.select_related('image').order_by('?'))
    try:
        ingredient = request.randomized_ingredients.pop()
    except IndexError:
        ingredient = None

    context.update({'ingredient': ingredient, 'classes': ['left', 'right'], 'is_small': kwargs.get('is_small', False)})

    return context
