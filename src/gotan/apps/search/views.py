from django.views.generic import FormView

from gotan.apps.search.forms import SearchForm
from gotan.lib.pagination_utils import get_result_paginator


class SearchView(FormView):
    template_name = 'gotan/search/search.html'
    form_class = SearchForm
    paginate_by = 20

    def dispatch(self, request, **kwargs):
        self.page = self.request.GET.get('page')
        self.query = request.GET.get('q')
        return super().dispatch(request, **kwargs)

    def get_form_kwargs(self):
        return {
            'q': self.query,
        }

    def get_context_data(self, **kwargs):
        ctx = super().get_context_data(**kwargs)
        results = ctx['form'].get_results(self.parent_page)
        queryset = get_result_paginator(queryset=results, paginate_by=self.paginate_by, current_page=0)
        if self.query:
            ctx['results'] = queryset
        return ctx
