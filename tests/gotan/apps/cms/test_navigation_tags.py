import pytest
from django.template import Context

from gotan.apps.cms.models import ArticlePage
from gotan.apps.cms.templatetags.navigation_tags import render_language_selector, render_main_menu
from tests.utils import _create_page_setup


@pytest.mark.django_db
class TestMainMenu:
    def setup_method(self):
        self.site = _create_page_setup(page_child_count=4)

    def test_main_menu_page(self, request):
        request.site = self.site
        request.LANGUAGE_CODE = 'nl'

        context = Context()
        context.update({'request': request, 'page': ArticlePage.objects.first()})
        result_context = render_main_menu(context=context)

        assert len(result_context['primary']) == 4
        assert len(result_context['primary'][0]['children']) == 4


@pytest.mark.django_db
class TestGetAvailableLanguages:
    def setup_method(self):
        self.site = _create_page_setup(page_child_count=4)

    def test_render(self):
        context = Context()
        result_context = render_language_selector(context=context)

        pages = result_context['language_home_pages']

        assert 'en' in pages.values_list('locale__language_code', flat=True)
