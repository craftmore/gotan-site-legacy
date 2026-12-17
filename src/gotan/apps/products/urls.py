from django.urls import path

from .views import CategoryList, ProductDetail, ProductList

urlpatterns = [
    path('', CategoryList.as_view(), name='category_list'),
    path('<slug:category_slug>/', ProductList.as_view(), name='product_list'),
    path('<slug:category_slug>/<slug:slug>/', ProductDetail.as_view(), name='product_detail'),
]
