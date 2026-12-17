import pytest
from wagtail_factories import ImageFactory

from gotan.apps.recipes.models import RecipeDetail
from tests.factories.pages import RecipeDetailFactory, RecipeOverviewFactory, TagFactory


@pytest.mark.django_db
class TestRecipeDetail:
    def setup_method(self):
        self.tag1 = TagFactory(name='Fish')
        self.tag2 = TagFactory(name='Meat')

    def test_get_context_related_recipes_less_than_2(self, rf):
        recipe1 = RecipeDetailFactory.create(tags=(self.tag1,))

        RecipeDetailFactory.create(tags=(self.tag1,))

        result = recipe1.get_context(rf)

        assert RecipeDetail.objects.count() == 2
        assert result.get('related_recipes') is None

    def test_get_context_related_recipes_equal_3(self, rf):
        recipe1 = RecipeDetailFactory.create(tags=(self.tag1,))

        recipe2 = RecipeDetailFactory.create(tags=(self.tag1,))
        recipe3 = RecipeDetailFactory.create(tags=(self.tag1,))
        recipe4 = RecipeDetailFactory.create(tags=(self.tag1,))

        result = recipe1.get_context(rf)

        assert RecipeDetail.objects.count() == 4
        assert len(result['related_recipes']) == 3
        assert recipe1 not in result['related_recipes']
        assert recipe2 in result['related_recipes']
        assert recipe3 in result['related_recipes']
        assert recipe4 in result['related_recipes']

    def test_get_context_related_recipes_not_related(self, rf):
        recipe1 = RecipeDetailFactory.create(tags=(self.tag1,))

        RecipeDetailFactory.create(tags=(self.tag2,))
        RecipeDetailFactory.create(tags=(self.tag2,))
        RecipeDetailFactory.create(tags=(self.tag2,))

        result = recipe1.get_context(rf)

        assert RecipeDetail.objects.count() == 4
        assert result.get('related_recipes') is None

    def test_get_context_related_recipes_mix(self, rf):
        recipe1 = RecipeDetailFactory.create(tags=(self.tag1,))

        recipe2 = RecipeDetailFactory.create(tags=(self.tag1,))
        recipe3 = RecipeDetailFactory.create(tags=(self.tag1,))
        recipe4 = RecipeDetailFactory.create(tags=(self.tag1,))

        RecipeDetailFactory.create(tags=(self.tag2,))
        RecipeDetailFactory.create(tags=(self.tag2,))
        RecipeDetailFactory.create(tags=(self.tag2,))

        result = recipe1.get_context(rf)

        assert RecipeDetail.objects.count() == 7
        assert len(result['related_recipes']) == 3
        assert recipe1 not in result['related_recipes']
        assert recipe2 in result['related_recipes']
        assert recipe3 in result['related_recipes']
        assert recipe4 in result['related_recipes']


@pytest.mark.django_db
class TestRecipeOverview:
    def test__get_paginated_queryset_no_recipes(self, rf):
        recipe_overview = RecipeOverviewFactory()
        request = rf.get(recipe_overview.url_path + '?page=1')

        result = recipe_overview.get_context(request)

        assert RecipeDetail.objects.count() == 0
        assert len(result['recipes']) == 0
        assert result['recipes'].has_other_pages() is False

    def test__get_paginated_queryset_9_recipes(self, rf):
        recipe_overview = RecipeOverviewFactory()
        request = rf.get(recipe_overview.url_path + '?page=1')

        for i in range(9):
            recipe = RecipeDetailFactory.build(title=f'recipe-detail-{i}', image=ImageFactory())
            recipe_overview.add_child(instance=recipe)

        result = recipe_overview.get_context(request)

        assert RecipeDetail.objects.count() == 9
        assert len(result['recipes']) == 9
        assert result['recipes'].has_other_pages() is False

    def test__get_paginated_queryset_10_recipes(self, rf):
        recipe_overview = RecipeOverviewFactory()
        request = rf.get(recipe_overview.url_path + '?page=1')

        for i in range(10):
            recipe = RecipeDetailFactory.build(title=f'recipe-detail-{i}', image=ImageFactory())
            recipe_overview.add_child(instance=recipe)

        result = recipe_overview.get_context(request)
        assert RecipeDetail.objects.count() == 10
        assert len(result['recipes']) == 9
        assert result['recipes'].has_other_pages() is True

        request = rf.get(recipe_overview.url_path + '?page=2')
        result = recipe_overview.get_context(request)
        assert len(result['recipes']) == 1
        assert result['recipes'].has_other_pages() is True
