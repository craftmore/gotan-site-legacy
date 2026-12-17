import pytest
from django.template import Context

from gotan.apps.cms.templatetags.pages_tags import replace_url_param


@pytest.mark.django_db
class TestPagesTags:
    def test_replace_url_param_no_request(self):
        context = Context()
        context.update({'request': None})
        result = replace_url_param(context=context, param_name='page', param_value=1)

        assert result == ''
