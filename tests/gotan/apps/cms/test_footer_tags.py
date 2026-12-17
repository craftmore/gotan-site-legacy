import pytest
from django.template import Context

from gotan.apps.cms.templatetags.footer_tags import render_footer
from tests.factories.locales import LocaleFactory
from tests.factories.pages import FooterMenuFactory, HomePageFactory


@pytest.mark.django_db
class TestMainMenu:
    def setup_method(self):
        locale = LocaleFactory(language_code='nl')
        self.footer = FooterMenuFactory(locale=locale)
        self.home_page = HomePageFactory(locale=locale)

    def test_render_footer_with_page(self):
        context = Context()
        context.update({'page': self.home_page})
        result_context = render_footer(context=context)

        assert result_context['footer'] == self.footer

    def test_render_footer_no_page(self):
        context = Context()
        result_context = render_footer(context=context)

        assert result_context.get('footer') is None
