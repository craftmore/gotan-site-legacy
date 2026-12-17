from django.urls import path

from gotan.apps.search.views import SearchView

urlpatterns = [
    path('', SearchView.as_view(), name='search'),
]
