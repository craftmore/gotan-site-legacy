from django import template
from django.utils.translation import get_language_info
from wagtail.models import Locale

from gotan.apps.cms.models import HomePage
from gotan.apps.search.models import SearchPage

register = template.Library()


def serialize_page(page):
    return {'pk': page.pk, 'title': page.title, 'url': page.url}


@register.inclusion_tag('gotan/cms/templatetags/main_menu.html', takes_context=True)
def render_main_menu(context):
    def _get_menu_children(parent_page):
        qs = parent_page.get_children().in_menu()
        if parent_page.live:
            return qs.live()

        return qs

    def _get_node(for_page):
        if for_page.depth < 6:
            children = [_get_node(child) for child in _get_menu_children(for_page)]
        else:
            children = []

        return {'page': serialize_page(for_page), 'children': children}

    locale = Locale.objects.get(language_code=context['request'].LANGUAGE_CODE)
    homepage = HomePage.objects.live().first().get_translation(locale=locale)

    context.update(
        {
            'primary': [_get_node(page) for page in _get_menu_children(homepage)],
            'search_page': homepage.get_descendants().live().type(SearchPage).first(),
        }
    )
    return context


def native_display(language):
    language_info = get_language_info(language.code)
    return language_info['name_local']


@register.inclusion_tag('gotan/cms/templatetags/language_selector.html', takes_context=True)
def render_language_selector(context):
    context['language_home_pages'] = HomePage.objects.live().prefetch_related('locale')
    return context
