from django.utils.translation import gettext_lazy as _
from wagtail import hooks
from wagtail.admin.viewsets.model import ModelViewSet, ModelViewSetGroup

from .models import Category, Product, ProductImage, ProductItem


class CategoryAdmin(ModelViewSet):
    model = Category
    menu_icon = "folder"
    icon = "folder"
    menu_label = "Product Category"
    list_display = ("__str__", "position")
    exclude_form_fields = []
    url_namespace = "product-category"


class ProductAdmin(ModelViewSet):
    model = Product
    menu_icon = "doc-full"
    icon = "doc-full"
    list_display = ("__str__", "category")
    list_filter = ("category",)
    exclude_form_fields = []


class ProductItemAdmin(ModelViewSet):
    model = ProductItem

    list_display = ("__str__", "product", "product__category")
    list_filter = ("product__category",)
    edit_template_name = "admin/productitem/edit.html"
    exclude_form_fields = []
    menu_icon = "list-ul"
    icon = "list-ul"


class ProductImageAdmin(ModelViewSet):
    model = ProductImage

    menu_label = _("Product Images")
    menu_icon = "image"
    icon = "image"
    list_display = ("__str__", "item__product", "item__product__category", "resource_type", "resource_sub_type")
    list_filter = ("item__product__category", "resource_type")
    inspect_view_enabled = True
    inspect_view_fields = ["image", "item", "resource_type", "resource_sub_type"]
    exclude_form_fields = []


class ProductsGroup(ModelViewSetGroup):
    items = [CategoryAdmin("product-category"), ProductAdmin(), ProductItemAdmin(), ProductImageAdmin()]
    menu_label = _("Products")
    menu_icon = "doc-full"
    icon = "doc-full"


@hooks.register("register_admin_viewset")
def chooser_viewset():
    return ProductsGroup()
