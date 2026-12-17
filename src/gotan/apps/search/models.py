from wagtail_app_pages.models import AppPageMixin

from gotan.apps.cms.models import AbstractBasePage


class SearchPage(AppPageMixin, AbstractBasePage):
    url_config = 'gotan.apps.search.urls'
