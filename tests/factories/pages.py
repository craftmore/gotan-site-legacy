import factory
from taggit.models import Tag
from wagtail_factories import ImageFactory, PageFactory

from gotan.apps.cms.models import ArticlePage, FooterMenu, HomePage
from gotan.apps.recipes.models import RecipeDetail, RecipeOverview
from tests.factories.locales import LocaleFactory


class HomePageFactory(PageFactory):
    title = factory.Sequence(lambda n: "title-{}".format(n))
    slug = factory.Sequence(lambda n: "slug-{}".format(n))
    locale = factory.SubFactory(LocaleFactory)
    show_in_menus = True

    class Meta:
        model = HomePage


class ArticlePageFactory(PageFactory):
    image = factory.SubFactory(ImageFactory)
    title = factory.Sequence(lambda n: "title-{}".format(n))
    slug = factory.Sequence(lambda n: "slug-{}".format(n))
    locale = factory.SubFactory(LocaleFactory)
    show_in_menus = True

    class Meta:
        model = ArticlePage


class FooterMenuFactory(factory.django.DjangoModelFactory):
    locale = factory.SubFactory(LocaleFactory)
    logo = factory.SubFactory(ImageFactory)

    class Meta:
        model = FooterMenu


class TagFactory(factory.django.DjangoModelFactory):
    name = factory.Sequence(lambda c: f"tag-{c}")

    class Meta:
        model = Tag


class RecipeDetailFactory(PageFactory):
    image = factory.SubFactory(ImageFactory)
    locale = factory.SubFactory(LocaleFactory)
    tags = factory.SubFactory(TagFactory)  # noqa
    ingredients_title = 'Ingredients'
    ingredients = '100g eggs'
    preparation_title = 'Preparation'
    preparation = 'cook the egs'

    class Meta:
        model = RecipeDetail

    @factory.post_generation
    def tags(self, create, extracted, **kwargs):  # noqa
        if not create:
            # Simple build, do nothing.
            return
        if extracted:
            # A list of groups were passed in, use them
            for tag in extracted:
                self.tags.add(tag)


class RecipeOverviewFactory(PageFactory):
    locale = factory.SubFactory(LocaleFactory)

    class Meta:
        model = RecipeOverview
