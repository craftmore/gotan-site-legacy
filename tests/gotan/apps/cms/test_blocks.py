import pytest
from wagtail_factories import ImageFactory

from gotan.apps.cms.blocks import InternalLinkBlock, RelatedPageBlock, TextBlock
from tests.factories.locales import LocaleFactory
from tests.factories.pages import ArticlePageFactory, HomePageFactory


@pytest.mark.django_db
class TestTextBlock:
    def setup_method(self):
        self.locale = LocaleFactory(language_code='nl')
        self.page = HomePageFactory(locale=self.locale)

    def test_struct_value_cta_text(self):
        block = TextBlock()

        struct_value = block.to_python(
            {
                'layout': 'one_column',
                'title': 'block title',
                'text': 'rich text',
                'cta': self.page.id,
                'cta_text': 'Custom title',
            }
        )
        value = struct_value.cta_text_value
        assert value == 'Custom title'

    def test_struct_value_no_cta_text(self):
        block = TextBlock()

        struct_value = block.to_python(
            {'layout': 'one_column', 'title': 'block title', 'text': 'rich text', 'cta': self.page.id}
        )
        value = struct_value.cta_text_value
        assert value == self.page.title


@pytest.mark.django_db
class TestInternalLinkBlock:
    def setup_method(self):
        self.locale = LocaleFactory(language_code='nl')
        self.page = HomePageFactory(locale=self.locale)

    def test_struct_value_link_text(self):
        block = InternalLinkBlock()

        struct_value = block.to_python(
            {
                'link_text': 'Custom title',
                'page': self.page.id,
            }
        )
        value = struct_value.link_text_value
        assert value == 'Custom title'

    def test_struct_value_no_link_text(self):
        block = InternalLinkBlock()

        struct_value = block.to_python(
            {
                'link_text': '',
                'page': self.page.id,
            }
        )

        value = struct_value.link_text_value
        assert value == self.page.title

    def test_struct_value_no_link_text_and_no_page(self):
        block = InternalLinkBlock()

        struct_value = block.to_python(
            {
                'link_text': '',
                'page': None,
            }
        )

        value = struct_value.link_text_value
        assert value == ''


@pytest.mark.django_db
class TestRelatedPagesBlock:
    def setup_method(self):
        self.locale = LocaleFactory(language_code='nl')
        self.page = ArticlePageFactory(locale=self.locale)

    def test_struct_value_no_title(self):
        block = RelatedPageBlock()

        struct_value = block.to_python(
            {
                'page': self.page.id,
            }
        )

        value = struct_value.title_value
        assert value == self.page.title

    def test_struct_value_title(self):
        block = RelatedPageBlock()

        struct_value = block.to_python({'page': self.page.id, 'title': 'This is the title'})

        value = struct_value.title_value
        assert value == 'This is the title'

    def test_struct_value_no_label(self):
        block = RelatedPageBlock()

        struct_value = block.to_python(
            {
                'page': self.page.id,
            }
        )

        value = struct_value.label_value
        assert value == self.page.label

    def test_struct_value_label(self):
        block = RelatedPageBlock()

        struct_value = block.to_python({'page': self.page.id, 'label': 'This is the label'})

        value = struct_value.label_value
        assert value == 'This is the label'

    def test_struct_value_no_image(self):
        block = RelatedPageBlock()

        struct_value = block.to_python(
            {
                'page': self.page.id,
            }
        )

        value = struct_value.image_value
        assert value == self.page.image

    def test_struct_value_image(self):
        block = RelatedPageBlock()

        image = ImageFactory()
        struct_value = block.to_python({'page': self.page.id, 'image': image.id})

        value = struct_value.image_value
        # Wagtail's ImageBlock attaches contextual_alt_text/decorative to the returned image, and
        # Image.__eq__ treats those as part of identity, so compare by pk to confirm it is the same image.
        assert value.pk == image.pk
