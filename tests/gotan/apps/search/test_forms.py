import pytest
from wagtail.contrib.search_promotions.models import Query

from gotan.apps.search.forms import SearchForm
from tests.factories.locales import LocaleFactory
from tests.factories.pages import HomePageFactory


@pytest.mark.django_db
class TestSearchForm:
    """Regression: Wagtail 7 dropped ``wagtail.search.models.Query``; importing the
    search form raised ImportError, so the site search returned a 500."""

    def setup_method(self):
        self.locale = LocaleFactory(language_code='nl')
        self.home = HomePageFactory(locale=self.locale)

    def test_get_results_runs_all_searches(self):
        form = SearchForm(q='kip')

        results = form.get_results(self.home)

        assert isinstance(results, list)
        assert form.fields['q'].initial == 'kip'

    def test_query_hit_is_recorded(self):
        SearchForm(q='kip')

        assert Query.get('kip').daily_hits.count() == 1

    def test_without_query_does_not_raise(self):
        # The view only shows results when a query is given, but it always calls get_results.
        form = SearchForm(q=None)

        form.get_results(self.home)
