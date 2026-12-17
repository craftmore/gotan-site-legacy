import random

from django.shortcuts import render
from django.utils.translation import activate
from django.views import View

from gotan.apps.recipes.models import RecipeDetail, RecipeOverview


class RandomRecipesView(View):
    http_method_names = [
        'post',
    ]
    ajax_templates = 'gotan/recipes/random_recipes.html'

    def post(self, request):
        overview_page = RecipeOverview.objects.get(pk=request.POST.get('pk'))

        recipe_detail_pks = overview_page.get_children().live().values('pk')
        recipes = RecipeDetail.objects.filter(pk__in=recipe_detail_pks)

        meat = recipes.filter(category='meat').order_by('?')[:1]
        fish = recipes.filter(category='fish').order_by('?')[:1]
        vegetarian = recipes.filter(category='vegetarian').order_by('?')[:1]

        result = list(meat.union(fish).union(vegetarian))

        random.shuffle(result)
        context = {'result': result}

        activate(overview_page.locale.language_code)
        return render(request, self.ajax_templates, context=context)
