from django.utils.translation import gettext_lazy as _
from wagtail import hooks
from wagtail.admin.viewsets.model import ModelViewSet, ModelViewSetGroup

from gotan.apps.faq.models import Category, FaqItem
from gotan.apps.faq.views import CategoryChooserViewSet


class CategoryModelAdmin(ModelViewSet):
    model = Category
    menu_label = _("Categories")
    menu_icon = "folder"
    icon = "folder"
    form_fields = ("title",)
    url_namespace = "faq-category"


class FaqModelAdmin(ModelViewSet):
    model = FaqItem
    menu_label = _("Questions")
    menu_icon = "help"
    icon = "help"
    list_display = ("question_value", "answer_value", "category", "ordering")
    list_filter = ("category",)
    form_fields = ("category", "question", "answer", "ordering")
    inspect_view_enabled = True


class FaqAdminGroup(ModelViewSetGroup):
    items = [CategoryModelAdmin("faq-category"), FaqModelAdmin()]
    menu_label = _("FAQ")
    menu_icon = "info-circle"


@hooks.register("register_admin_viewset")
def register_faq_viewsetgroup():
    return FaqAdminGroup()


@hooks.register("register_admin_viewset")
def chooser_viewset():
    return CategoryChooserViewSet("category_chooser", url_prefix="category-chooser")
