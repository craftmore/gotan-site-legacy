from modeltranslation.translator import TranslationOptions, register

from .models import Category, NutrionType, Product, ProductItem


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('name', 'slug')
    fallback_languages = {'default': ()}


@register(Product)
class ProductTranslationOptions(TranslationOptions):
    fields = ('name', 'slug', 'ingredients', 'allergens_contains', 'allergens_might_contain', 'available_for_language')
    fallback_languages = {'default': ()}


@register(ProductItem)
class ProductItemTranslationOptions(TranslationOptions):
    fields = ('name', 'slug', 'marketing_info', 'available_for_language')
    fallback_languages = {'default': ()}


@register(NutrionType)
class NutrionTypeTranslationOptions(TranslationOptions):
    fields = ('name',)
    fallback_languages = {'default': ()}
