from django.urls import path

from gotan.apps.recipes.views import RandomRecipesView

urlpatterns = [
    path("api/random-recipes/", RandomRecipesView.as_view(), name='random-recipes'),
]
