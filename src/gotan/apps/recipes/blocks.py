from django.forms.utils import ErrorList
from django.utils.translation import gettext_lazy as _
from wagtail import blocks
from wagtail.blocks.struct_block import StructBlockValidationError


class RandomRecipesBlock(blocks.StructBlock):
    title = blocks.CharBlock()
    sub_title = blocks.CharBlock()
    recipe_page = blocks.PageChooserBlock()

    def clean(self, value):
        from .models import RecipeOverview

        result = super().clean(value)

        error_list = []
        if not isinstance(value['recipe_page'].specific, RecipeOverview):
            error_list.append(_("Random recipes block should point to a recipe overview page"))

        if error_list:
            errors = {'recipe_page': ErrorList(error_list)}
            raise StructBlockValidationError(errors)

        return result

    def get_context(self, value, parent_context=None):
        context = super().get_context(value, parent_context)
        context['recipes'] = value['recipe_page'].get_children().live().specific().order_by('?')[:3]
        return context

    class Meta:
        template = 'gotan/recipes/blocks/random_recipes.html'
        label = _("Random recipes")
