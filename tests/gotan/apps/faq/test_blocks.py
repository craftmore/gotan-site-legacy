import pytest

from gotan.apps.faq.blocks import FaqBlock
from gotan.apps.faq.models import FaqItem
from tests.factories.faq import FaqItemFactory


@pytest.mark.django_db
class TestFaqBlock:
    def test_get_context(self):
        block = FaqBlock()
        faq_item = FaqItemFactory()

        struct_value = block.to_python(
            {
                'title': 'Questions and Answers',
            }
        )
        assert list(block.get_context(struct_value)['items']) == list(FaqItem.objects.all())
        assert block.get_context(struct_value)['items'][0] == faq_item
