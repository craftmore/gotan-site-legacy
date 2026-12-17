from django.db import models
from django.utils.translation import gettext_lazy as _
from wagtail.admin.panels import FieldPanel, MultiFieldPanel, ObjectList, TabbedInterface
from wagtail.fields import StreamField
from wagtail.images.models import Image
from wagtail.models import Page
from wagtail.snippets.models import register_snippet

from gotan.apps.cms import blocks
from gotan.apps.cms.utils import class_library
from gotan.apps.contact.blocks import ContactFormContainerBlock
from gotan.apps.faq.blocks import FaqBlock
from gotan.apps.recipes.blocks import RandomRecipesBlock

BASE_BLOCKS = [
    ("imagehero", blocks.ImageHero()),
    ("texthero", blocks.TextHero()),
    ("feature", blocks.FeatureBlock()),
    ("textblock", blocks.TextBlock()),
    ("faqblock", FaqBlock()),
    ("videoblock", blocks.VideoBlock()),
    ("qablock", blocks.QaBlock()),
    ("quoteblock", blocks.QuoteBlock()),
    ("storytellingblock", blocks.StorytellingBlock()),
    ("socialmediastreamblock", blocks.SocialmediastreamBlock()),
    ("imagetextblock", blocks.ImageTextBlock()),
    ("profile", blocks.ProfileBlock()),
    ("recipesblock", blocks.RelatedRecipesBlock()),
    ("relatedpagesblock", blocks.RelatedPagesBlock()),
    ("embeddedformblock", blocks.EmbeddedFormBlock()),
    ("didyouknowblock", blocks.DidYouKnowBlock()),
    ("contactformblock", ContactFormContainerBlock()),
]

THEME_MAIN = "main"
THEME_PROFESSIONAL = "professional"

THEME_CHOICES = [
    (THEME_MAIN, _("main")),
    (THEME_PROFESSIONAL, _("professional")),
]


class AbstractBasePage(Page):
    page_theme = "default"
    theme = models.CharField(
        choices=THEME_CHOICES, max_length=max([len(c) for c, _ in THEME_CHOICES]), default=THEME_CHOICES[0][0]
    )
    show_in_header = models.BooleanField(default=False)

    promote_panels = Page.promote_panels + [
        FieldPanel("show_in_header"),
    ]

    settings_panels = Page.settings_panels + [
        FieldPanel("theme"),
    ]

    @classmethod
    def get_header_pages_for_locale(self, locale):
        results = None

        for _class in class_library.page_classes:
            qs = _class.objects.filter(locale=locale, show_in_header=True).values_list("pk", flat=True)
            if results:
                results = results.union(qs)
            else:
                results = qs

        return Page.objects.filter(pk__in=results).live().specific()

    class Meta:
        abstract = True


class HomePage(AbstractBasePage):
    parent_page_types = ["wagtailcore.Page"]
    template = "gotan/cms/home_page.html"

    content = StreamField(
        [
            ("relatedpagesblock", blocks.RelatedPagesBlock()),
            ("feature", blocks.FeatureBlock()),
            ("portalcards", blocks.PortalCardSetBlock()),
            ("videohero", blocks.VideoHero()),
            ("socialmediastreamblock", blocks.SocialmediastreamBlock()),
            ("randomrecipes", RandomRecipesBlock()),
            ("didyouknowblock", blocks.DidYouKnowBlock()),
        ],
        use_json_field=True,
    )

    content_panels = AbstractBasePage.content_panels + [
        FieldPanel("content"),
    ]


class ArticlePage(AbstractBasePage):
    template = "gotan/cms/article_page.html"
    page_theme = "component"

    image = models.ForeignKey("wagtailimages.Image", null=True, on_delete=models.SET_NULL, related_name="+")

    label = _("Article")

    content = StreamField(BASE_BLOCKS, use_json_field=True)

    content_panels = [
        MultiFieldPanel(
            heading=_("Article Page"),
            children=[
                FieldPanel("title"),
                FieldPanel("image"),
            ],
        ),
        FieldPanel("content"),
    ]


class StoryPage(AbstractBasePage):
    page_theme = "story"
    template = "gotan/cms/story_page.html"

    image = models.ForeignKey("wagtailimages.Image", null=True, on_delete=models.SET_NULL, related_name="+")
    sub_title = models.CharField(max_length=200, null=True, blank=True)

    hero_content = StreamField(
        [
            ("textblock", blocks.TextBlock()),
            ("profile", blocks.ProfileBlock()),
        ],
        null=True,
        blank=True,
        use_json_field=True,
    )

    content = StreamField(
        [
            ("feature", blocks.FeatureBlock()),
            ("textblock", blocks.TextBlock()),
            ("faqblock", FaqBlock()),
            ("videoblock", blocks.VideoBlock()),
            ("qablock", blocks.QaBlock()),
            ("quoteblock", blocks.QuoteBlock()),
            ("storytellingblock", blocks.StorytellingBlock()),
            ("imagetextblock", blocks.ImageTextBlock()),
            ("profile", blocks.ProfileBlock()),
            ("recipesblock", blocks.RelatedRecipesBlock()),
            ("relatedpagesblock", blocks.RelatedPagesBlock()),
            ("didyouknowblock", blocks.DidYouKnowBlock()),
        ],
        use_json_field=True,
    )

    label = _("Story")

    content_panels = [
        MultiFieldPanel(
            heading=_("Hero"),
            children=[
                FieldPanel("title"),
                FieldPanel("sub_title"),
                FieldPanel("image"),
                FieldPanel("hero_content"),
            ],
            classname="collapsible",
        ),
        FieldPanel("content"),
    ]


class PortalPage(AbstractBasePage):
    page_theme = "component"
    template = "gotan/cms/portal_page.html"

    content = StreamField(
        BASE_BLOCKS + [("portalcards", blocks.PortalCardSetBlock()), ("downloadpdf", blocks.DownloadPdfBlock())],
        use_json_field=True,
    )

    content_panels = AbstractBasePage.content_panels + [FieldPanel("content")]


class TimelinePage(AbstractBasePage):
    page_theme = "default"
    template = "gotan/cms/timeline_page.html"
    image = models.ForeignKey(
        "wagtailimages.Image",
        null=True,
        on_delete=models.SET_NULL,
        related_name="+",
        help_text=_("This image will be used in related blocks."),
    )

    timeline = StreamField(
        [
            ("timeline", blocks.TimeLineItemBlock()),
        ],
        use_json_field=True,
    )
    label = _("Timeline")

    content_panels = [
        MultiFieldPanel(
            heading=_("Timeline"),
            children=[
                FieldPanel("title"),
                FieldPanel("image"),
            ],
        ),
        FieldPanel("timeline"),
    ]


@register_snippet
class Ingredient(models.Model):
    name = models.CharField(max_length=255, help_text=_("The name of the ingredient"))
    image = models.ForeignKey(Image, null=True, on_delete=models.SET_NULL, related_name="+")

    panels = [
        MultiFieldPanel(
            heading=_("Ingredient"),
            children=[
                FieldPanel("name"),
                FieldPanel("image"),
            ],
        ),
    ]

    def __str__(self):
        return self.name

    class Meta:
        ordering = ["name"]


@register_snippet
class FooterMenu(models.Model):
    locale = models.ForeignKey("wagtailcore.Locale", null=True, on_delete=models.PROTECT, related_name="footers")

    newsletter = models.BooleanField(default=False)
    logo = models.ForeignKey("wagtailimages.Image", null=True, on_delete=models.SET_NULL, related_name="+")
    content = StreamField(
        [
            ("Links", blocks.FooterColumnContainer()),
        ],
        use_json_field=True,
    )

    legal_links = StreamField([("link", blocks.InternalLinkBlock())], use_json_field=True)

    legal_links_panels = [
        FieldPanel("legal_links"),
    ]

    footer_panels = [
        MultiFieldPanel(
            heading=_("Footer"), children=[FieldPanel("logo"), FieldPanel("locale"), FieldPanel("newsletter")]
        ),
        FieldPanel("content"),
    ]

    edit_handler = TabbedInterface(
        [
            ObjectList(footer_panels, heading="Footer"),
            ObjectList(legal_links_panels, heading=_("Legal links")),
        ]
    )

    def __str__(self):
        return self.locale.language_code

    class Meta:
        verbose_name = _("Footer")
