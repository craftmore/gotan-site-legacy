from modeltranslation.translator import TranslationOptions, register

from .models import Category, FaqItem


@register(Category)
class CategoryTranslationOptions(TranslationOptions):
    fields = ('title',)
    fallback_languages = {'default': ()}


@register(FaqItem)
class FaqItemTranslationOptions(TranslationOptions):
    fields = ('question', 'answer')
    fallback_languages = {'default': ()}
