from wagtail_factories import ImageFactory, PageFactory, SiteFactory

from tests.factories.locales import LocaleFactory
from tests.factories.pages import ArticlePageFactory, HomePageFactory


def _create_page_setup(page_child_count):
    locales = [LocaleFactory(language_code='nl'), LocaleFactory(language_code='en')]

    site = SiteFactory()
    root = PageFactory(title='Root', parent=None)
    for locale in locales:
        homepage = HomePageFactory(title='Home', parent=root, locale=locale)
        site.root_page = homepage
        for index in range(page_child_count):
            content_page = ArticlePageFactory.build(
                title=f'content-page-{homepage.depth}-{index}',
                show_in_menus=True,
                locale=locale,
                image=ImageFactory(),
            )
            homepage.add_child(instance=content_page)
            for child_index in range(page_child_count):
                child_content_page = ArticlePageFactory.build(
                    title=f'content-page-{homepage.depth}-{index}',
                    show_in_menus=True,
                    locale=locale,
                    image=ImageFactory(),
                )
                content_page.add_child(instance=child_content_page)
    return site
