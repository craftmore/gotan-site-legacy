import logging

from django.db import models
from django.utils.translation import gettext_lazy as _
from modelcluster.contrib.taggit import ClusterTaggableManager
from modelcluster.fields import ParentalKey
from taggit.models import TaggedItemBase
from wagtail.admin.panels import FieldPanel, FieldRowPanel, InlinePanel, MultiFieldPanel
from wagtail.embeds.embeds import get_embed
from wagtail.embeds.exceptions import EmbedException
from wagtail.fields import RichTextField

from gotan.apps.cms.models import AbstractBasePage
from gotan.apps.products.models import Product
from gotan.apps.recipes.forms import RecipePageForm
from gotan.lib.pagination_utils import get_result_paginator

logger = logging.getLogger(__name__)


class RecipeOverview(AbstractBasePage):
    subpage_types = ["recipes.RecipeDetail"]
    template = 'gotan/recipes/recipe_overview_page.html'
    ajax_template = 'gotan/recipes/recipe_list.html'
    recipe_paginate_by = 9

    filter_config = [
        {
            'name': 'category',
            'filter_kwarg': 'category',
            'verbose': _("Category"),
            'radio': False,
            'options': [
                {'value': 'fish', 'verbose': _("Fish")},
                {'value': 'meat', 'verbose': _("Meat")},
                {'value': 'vegetarian', 'verbose': _("Vegetarian")},
            ],
        },
        {
            'name': 'duration',
            'filter_kwarg': 'duration__lte',
            'verbose': _("Maximum duration"),
            'radio': True,
            'options': [
                {'value': 20, 'verbose': _("Max 20 min")},
                {'value': 40, 'verbose': _("Max 40 min")},
                {'value': 60, 'verbose': _("Max 60 min")},
                {'value': 10000, 'verbose': _("All times")},
            ],
        },
        {
            'name': 'persons',
            'filter_kwarg': 'persons',
            'verbose': _("Persons"),
            'radio': False,
            'options': [
                {'value': 2, 'verbose': _("2 pers")},
                {'value': 4, 'verbose': _("4 pers")},
                {'value': 6, 'verbose': _("6 pers")},
                {'value': 8, 'verbose': _("8 pers")},
            ],
        },
    ]

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request)

        qs = self._get_recipes(request)

        context.update(
            {
                'recipes': self._get_paginator(qs, request),
                'filters': self._get_filters(self._get_recipes(request), request),
                'filters_active': self._get_filters_active(request),
            }
        )

        return context

    def _get_filters_active(self, request):
        return any(
            [
                request.GET.getlist('category'),
                request.GET.get('duration'),
                request.GET.getlist('persons'),
            ]
        )

    def _get_recipes(self, request):
        qs = self._get_queryset(request)

        if category_filters := request.GET.getlist('category'):
            qs = qs.filter(category__in=category_filters)

        if duration_filter := request.GET.get('duration'):
            qs = qs.filter(duration__lte=duration_filter)

        if persons_filters := request.GET.getlist('persons'):
            qs = qs.filter(persons__in=persons_filters)

        return qs

    def _get_queryset(self, request):
        pages_pk = self.get_children().live().values('pk')
        return RecipeDetail.objects.filter(pk__in=pages_pk).order_by('-last_published_at')

    def _get_paginator(self, qs, request):
        return get_result_paginator(
            queryset=qs, paginate_by=self.recipe_paginate_by, current_page=request.GET.get('page')
        )

    def _get_filters(self, qs, request):
        filter_spec = self.filter_config[:]

        for filter_i, recipe_filter in enumerate(filter_spec):
            filter_kwarg = recipe_filter['filter_kwarg']
            filter_name = recipe_filter['name']
            for option_i, option in enumerate(recipe_filter['options']):
                filter_spec[filter_i]['options'][option_i]['count'] = qs.filter(
                    **{filter_kwarg: option['value']}
                ).count()
                is_active = request.GET.get(filter_name) == str(option['value'])
                filter_spec[filter_i]['options'][option_i]['active'] = is_active

        return filter_spec


class RecipeTag(TaggedItemBase):
    content_object = ParentalKey(
        "recipes.RecipeDetail",
        on_delete=models.SET_NULL,
        related_name="tagged_items",
        blank=True,
        null=True,
    )


RECIPE_CATEGORY_CHOICES = [
    ('fish', _("Fish")),
    ('meat', _("Meat")),
    ('vegetarian', _("Vegetarian")),
]


class RecipeDetail(AbstractBasePage):
    subpage_types = []
    parent_page_types = ["recipes.RecipeOverview"]
    template = 'gotan/recipes/recipe_detail_page.html'
    page_theme = 'recipe-product'
    base_form_class = RecipePageForm

    image = models.ForeignKey('wagtailimages.Image', null=True, on_delete=models.SET_NULL, related_name='+')

    category = models.CharField(
        choices=RECIPE_CATEGORY_CHOICES,
        help_text=_(
            "The category is used in the random recipes chooser."
            " If 'Other' is chosen it will not be used in the random recipes chooser"
        ),
        max_length=max([len(c[0]) for c in RECIPE_CATEGORY_CHOICES]),
        default=RECIPE_CATEGORY_CHOICES[1][0],
    )

    tags = ClusterTaggableManager(
        through=RecipeTag,
        blank=True,
        help_text=_(
            "A comma separated list of tags, Example: Healthy,Mild,Spicy."
            " Related recipes will be based upon the tags."
        ),
    )

    persons = models.PositiveIntegerField(default=0, help_text=_("Fill in how many perons can eat from this recipe"))
    duration = models.PositiveIntegerField(
        default=0, help_text=_("Fill in how many minutes this recipe takes to make")
    )

    ingredients_title = models.CharField(max_length=255)
    ingredients = RichTextField(features=['ul'])

    preparation_title = models.CharField(max_length=255)
    preparation = RichTextField(features=['ul', 'ol', 'bold', 'italic', 'link'])

    video_title = models.CharField(null=True, blank=True, max_length=255, help_text=_("Optional video title"))
    video_url = models.URLField(null=True, blank=True, help_text=_("Optional video embed url."))
    video_placeholder = models.ForeignKey(
        'wagtailimages.Image', null=True, blank=True, on_delete=models.SET_NULL, related_name='recipe_placeholders'
    )

    did_you_know_title = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text=_("Can be left empty if there doesn't needs to be a 'did you know'."),
    )
    did_you_know = models.TextField(null=True, blank=True)

    label = _("Recipe")

    def get_context(self, request, *args, **kwargs):
        context = super().get_context(request)
        recipe_detail_pks = self.get_siblings(inclusive=False).specific().live().values('pk')
        tags = self.tags.all()
        related_recipes = RecipeDetail.objects.filter(pk__in=recipe_detail_pks, tags__in=tags).order_by('?')[:3]
        if related_recipes.count() >= 2:
            context['related_recipes'] = related_recipes

        # Set embed video
        if self.video_url:
            try:
                embed_video = get_embed(self.video_url)
            except EmbedException:
                logger.error(
                    "EmbedException raised for the given video url",
                    extra={
                        'video_url': self.video_url,
                    },
                )
            else:
                context['embed_video'] = embed_video

        return context

    content_panels = [
        MultiFieldPanel(
            heading=_("Hero"),
            children=[
                FieldPanel("title"),
                FieldPanel("image"),
                FieldPanel("category"),
                FieldPanel("tags"),
            ],
        ),
        MultiFieldPanel(
            heading=_("Details"),
            children=[
                FieldRowPanel(
                    [
                        FieldPanel("persons"),
                        FieldPanel("duration"),
                    ]
                ),
            ],
        ),
        MultiFieldPanel(
            heading=_("Preparation"),
            children=[
                FieldPanel("preparation_title"),
                FieldPanel("preparation"),
            ],
        ),
        MultiFieldPanel(
            heading=_("Video"),
            children=[
                FieldPanel("video_url"),
                FieldPanel("video_placeholder"),
                FieldPanel("video_title"),
            ],
        ),
        MultiFieldPanel(
            heading=_("Ingredients"),
            children=[
                FieldPanel("ingredients_title"),
                FieldPanel("ingredients"),
            ],
        ),
        MultiFieldPanel(
            heading=_("Did you know?"),
            children=[
                FieldPanel("did_you_know_title"),
                FieldPanel("did_you_know"),
            ],
        ),
        InlinePanel('related_products', label=_("related products"), max_num=3),
    ]


class ProductRecipe(models.Model):
    product = models.ForeignKey(Product, on_delete=models.CASCADE, related_name='recipes')
    recipe = ParentalKey(RecipeDetail, on_delete=models.CASCADE, related_name='related_products')
