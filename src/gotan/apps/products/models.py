from django.conf import settings
from django.contrib.postgres.fields import ArrayField
from django.db import models
from django.db.models import Q
from django.utils.text import slugify
from django.utils.translation import get_language
from django.utils.translation import gettext_lazy as _
from django.utils.translation import override
from wagtail.admin.panels import FieldPanel
from wagtail.fields import RichTextField
from wagtail.images.models import Image
from wagtail.search import index
from wagtail_app_pages.models import AppPageMixin

from gotan.apps.cms.models import THEME_CHOICES, THEME_MAIN, AbstractBasePage
from gotan.lib.helpers import LanguagePanelInterface

COLOR_CHOICES = [
    ('#a5bcec', _('Perano (blue)')),
    ('#9e9acb', _('Wistful (purple)')),
    ('#ee9b33', _('Yellow Sea (orange)')),
    ('#e7718f', _('Deep Blush (pink)')),
    ('#93c9d4', _('Regent St Blue (azure blue)')),
    ('#afb959', _('Olive Green (green)')),
    ('#f27a52', _('Burnt Sienna (red)')),
    ('#96ccc2', _('Sinbad (mint green)')),
]


class ProductPage(AppPageMixin, AbstractBasePage):
    url_config = 'gotan.apps.products.urls'
    page_theme = 'recipe-product'


class AutoSlugBase(models.Model):
    name = models.CharField(max_length=200)
    slug = models.SlugField(max_length=100, blank=True)

    def __str__(self):
        return self.name

    def save(self, *args, **kwargs):
        for language_code, __ in settings.LANGUAGES:
            with override(language_code):
                if not self.slug:
                    self.slug = slugify(self.name)
        super().save(*args, **kwargs)

    class Meta:
        abstract = True
        ordering = ('name',)


class Category(AutoSlugBase):
    image = models.ForeignKey(Image, null=True, on_delete=models.SET_NULL, related_name='+')

    top_ingredient_image = models.ForeignKey(Image, null=True, on_delete=models.SET_NULL, related_name='+')
    middle_ingredient_image = models.ForeignKey(Image, null=True, on_delete=models.SET_NULL, related_name='+')
    bottom_ingredient_image = models.ForeignKey(Image, null=True, on_delete=models.SET_NULL, related_name='+')

    external_link = models.URLField(_("optional redirect url"), max_length=200, blank=True, null=True)

    position = models.PositiveSmallIntegerField(default=0)
    color_code = models.CharField(
        choices=COLOR_CHOICES, max_length=max([len(s) for s, _ in COLOR_CHOICES]), default=COLOR_CHOICES[0][0]
    )

    edit_handler = LanguagePanelInterface(
        general_panels=[
            FieldPanel('image'),
            FieldPanel('top_ingredient_image'),
            FieldPanel('middle_ingredient_image'),
            FieldPanel('bottom_ingredient_image'),
            FieldPanel('color_code'),
            FieldPanel('position'),
            FieldPanel('external_link'),
        ],
        translatable_fields=[
            ('name', FieldPanel),
        ],
    )

    def get_product_items_filtered(self, theme):
        return (
            ProductItem.objects.filter(
                available_for_themes__contains=[theme], available_for_language=True, product__category=self
            )
            .exclude(Q(slug='') | Q(slug__isnull=True))
            .select_related('product')
            .select_related('product__category')
        )

    class Meta:
        ordering = ('position',)
        verbose_name_plural = _('categories')


class Product(index.Indexed, AutoSlugBase):
    category = models.ForeignKey(Category, null=True, on_delete=models.SET_NULL, related_name='products')

    pim_id = models.PositiveIntegerField(unique=True, null=True, blank=True)
    ingredients = RichTextField(max_length=500, null=True, blank=True)
    allergens_contains = ArrayField(models.CharField(max_length=200), null=True, blank=True)
    allergens_might_contain = ArrayField(models.CharField(max_length=200), null=True, blank=True)
    description = RichTextField(null=True)

    available_for_language = models.BooleanField(default=True)

    @property
    def first_image(self):
        image = ProductImage.objects.filter(
            item__product=self, resource_type='Packshot', resource_sub_type='FRONTSHOT'
        ).first()
        return image.image if image else None

    @property
    def last_image(self):
        image = ProductImage.objects.filter(
            item__product=self, resource_type='Packshot', resource_sub_type='FRONTSHOT'
        ).last()
        return image.image if image else None

    @property
    def marketing_info(self):
        return self.items.exclude(marketing_info='').values_list('marketing_info', flat=True).first()

    @property
    def title(self):
        return self.name

    @property
    def search_description(self):
        return self.description

    @property
    def url(self):
        language_code = get_language()
        product_page = ProductPage.objects.filter(locale__language_code=language_code).first()

        item = self.items.first()
        if self.category:
            return product_page.reverse('product_detail', category_slug=self.category.slug, slug=item.slug)
        return None

    panels = [
        FieldPanel('category'),
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('description'),
        FieldPanel('ingredients'),
        FieldPanel('pim_id'),
    ]
    search_fields = [
        index.AutocompleteField('name', boost=10),
        index.AutocompleteField('slug', boost=10),
    ]


class ProductItem(AutoSlugBase):
    def get_default_theme():
        return [THEME_MAIN]

    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='items')
    pim_id = models.PositiveIntegerField(null=True, blank=True)
    marketing_info = models.TextField(blank=True, null=True)
    available_for_themes = ArrayField(
        models.CharField(
            max_length=max([len(c[0]) for c in THEME_CHOICES]), choices=THEME_CHOICES, default=THEME_MAIN
        ),
        default=get_default_theme,
    )
    available_for_language = models.BooleanField(default=True)
    product_ean = models.CharField(max_length=50, null=True, blank=True)

    panels = [
        FieldPanel('product'),
        FieldPanel('name'),
        FieldPanel('slug'),
        FieldPanel('marketing_info'),
    ]

    def __str__(self):
        return self.product.name or self.name


class ProductImage(models.Model):
    item = models.ForeignKey(ProductItem, on_delete=models.CASCADE, related_name='images')
    image = models.ForeignKey(Image, on_delete=models.CASCADE, related_name='+')
    resource_type = models.CharField(max_length=200, blank=True, null=True)
    resource_sub_type = models.CharField(max_length=200, blank=True, null=True)

    panels = [
        FieldPanel('item'),
        FieldPanel('image'),
        FieldPanel('resource_type'),
        FieldPanel('resource_sub_type'),
    ]

    def __str__(self):
        label = ' / '.join(filter(None, [self.resource_type, self.resource_sub_type]))
        return f'{self.item} ({label})' if label else str(self.item)


class NutrionType(models.Model):
    key = models.CharField(max_length=20, primary_key=True)
    name = models.CharField(max_length=200)


class Nutrion(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='nutrion_lines')
    nutrion_type = models.ForeignKey(NutrionType, on_delete=models.CASCADE, related_name='+')
    value = models.CharField(max_length=200)
    position = models.PositiveSmallIntegerField(default=0)

    def __str__(self):
        return f'{self.nutrion_type}: {self.value}'

    class Meta:
        ordering = ('position', 'pk')
