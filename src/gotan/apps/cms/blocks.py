from django.forms.utils import ErrorList
from django.utils.translation import gettext_lazy as _
from wagtail import blocks
from wagtail.blocks.struct_block import StructBlockValidationError
from wagtail.documents.blocks import DocumentChooserBlock
from wagtail.embeds.blocks import EmbedBlock
from wagtail.images.blocks import ImageBlock

from gotan.apps.cms.choices import (
    BLOCK_LAYOUT,
    BLOCK_LAYOUT_DEFAULT,
    TEXT_BLOCK_LAYOUT,
    TEXT_BLOCK_LAYOUT_DEFAULT,
    THEME,
    THEME_DEFAULT,
)

RICHTEXT_SIMPLE_FEATURES = ["bold", "italic", "ol", "ul", "hr"]


class VideoHero(blocks.StructBlock):
    title = blocks.CharBlock(required=True)
    video = DocumentChooserBlock(required=True)
    image = ImageBlock(required=True)

    class Meta:
        template = "gotan/cms/blocks/video_hero.html"
        label = _("Video Hero")


class ImageHero(blocks.StructBlock):
    title = blocks.CharBlock(required=True)
    sub_title = blocks.CharBlock(required=False)
    image = ImageBlock(required=True)

    class Meta:
        template = "gotan/cms/blocks/image_hero.html"
        label = _("Image Hero")


class TextHero(blocks.StructBlock):
    title = blocks.CharBlock(required=True)

    class Meta:
        template = "gotan/cms/blocks/text-hero.html"
        label = _("Text Hero")


class PortalCardBlock(blocks.StructBlock):
    title = blocks.CharBlock(help_text=_("if left empty, it will show the title of the linked page"), required=False)
    image = ImageBlock(required=True)
    page = blocks.PageChooserBlock(required=True)

    class Meta:
        template = "gotan/cms/blocks/portal_card.html"


class PortalCardSetBlock(blocks.StructBlock):
    cards = blocks.StreamBlock([("cards", PortalCardBlock())], min_num=2, max_num=6)

    class Meta:
        template = "gotan/cms/blocks/portal_card_set.html"


class CtaStructValue(blocks.StructValue):
    @property
    def cta_text_value(self):
        return self["cta_text"] if self.get("cta_text") else self["cta"].title


class TextBlock(blocks.StructBlock):
    layout = blocks.ChoiceBlock(
        choices=TEXT_BLOCK_LAYOUT,
        default=TEXT_BLOCK_LAYOUT_DEFAULT,
        required=True,
        help_text=_("How the text block will be displayed."),
    )
    title = blocks.CharBlock(max_length=255, required=False)
    text = blocks.RichTextBlock(features=["ol", "ul", "bold", "italic", "link", "hr"])
    cta = blocks.PageChooserBlock(
        required=False, help_text=_("If there is no page chosen then the button wil not be shown.")
    )
    cta_external_url = blocks.URLBlock(required=False)
    cta_text = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text=_("If you choose a page, and no CTA text is filled in it will fall back on the page title."),
    )

    def clean(self, value):
        results = super().clean(value)

        cta_external_url = value.get("cta_external_url", "")
        cta_link = value.get("cta", "")
        cta_link_text = value.get("cta_text", "")

        errors = {}

        if all([cta_external_url, cta_link]):
            error_list = ErrorList(
                [
                    _("This block can't have both an external url and a link"),
                ]
            )
            errors["cta"] = error_list

        if cta_external_url and not cta_link_text:
            error_list = ErrorList(
                [
                    _("This field is required when using external url"),
                ]
            )
            errors["cta_text"] = error_list

        if errors:
            raise StructBlockValidationError(errors)
        return results

    class Meta:
        value_class = CtaStructValue
        template = "gotan/cms/blocks/text_block.html"
        label = _("Text")


class FeatureBlock(blocks.StructBlock):
    theme = blocks.ChoiceBlock(
        choices=THEME,
        default=THEME_DEFAULT,
        required=True,
        help_text=_("If purple is chosen the text block will be purple"),
    )
    layout = blocks.ChoiceBlock(
        choices=BLOCK_LAYOUT,
        default=BLOCK_LAYOUT_DEFAULT,
        required=True,
        help_text=_("If right orientated is chosen the text block will be on the right"),
    )

    title = blocks.CharBlock()
    sub_title = blocks.CharBlock()
    image = ImageBlock()
    text = blocks.RichTextBlock(features=RICHTEXT_SIMPLE_FEATURES)

    cta_link = blocks.PageChooserBlock(required=False)
    cta_external_url = blocks.URLBlock(required=False)
    cta_link_text = blocks.CharBlock(required=False)

    def clean(self, value):
        results = super().clean(value)

        cta_external_url = value.get("cta_external_url", "")
        cta_link = value.get("cta_link", "")
        cta_link_text = value.get("cta_link_text", "")

        errors = {}

        if all([cta_external_url, cta_link]):
            error_list = ErrorList(
                [
                    _("This block can't have both an external url and a link"),
                ]
            )
            errors["cta_link"] = error_list

        if cta_external_url and not cta_link_text:
            error_list = ErrorList(
                [
                    _("This field is required when using external url"),
                ]
            )
            errors["cta_link_text"] = error_list

        if errors:
            raise StructBlockValidationError(errors)
        return results

    class Meta:
        template = "gotan/cms/blocks/feature.html"


class VideoBlock(blocks.StructBlock):
    embed = EmbedBlock()
    image = ImageBlock(required=True)

    class Meta:
        template = "gotan/cms/blocks/video_block.html"
        label = _("Video")


class SocialmediastreamBlock(blocks.StructBlock):
    title = blocks.CharBlock(
        max_length=50, required=False, help_text=_("This title will be shown above the Socialmediastream block.")
    )

    class Meta:
        template = "gotan/cms/blocks/socialmediastream_block.html"
        label = _("Socialmediastream")


class QaItemBlock(blocks.StructBlock):
    question = blocks.CharBlock(required=True)
    answer = blocks.RichTextBlock(features=["ol", "ul", "bold", "italic", "link", "hr"])

    class Meta:
        label = _("Q&A Item")


class QaBlock(blocks.StructBlock):
    layout = blocks.ChoiceBlock(
        choices=BLOCK_LAYOUT,
        default=BLOCK_LAYOUT_DEFAULT,
        required=True,
        help_text=_("If right orientated is chosen the image will be on the left and the Q&A on the right"),
    )
    image = ImageBlock(required=True)
    title = blocks.CharBlock(required=True)
    intro_text = blocks.RichTextBlock(required=False, features=["ol", "ul", "bold", "italic", "link", "hr"])
    qa_items = blocks.ListBlock(QaItemBlock())

    class Meta:
        label = _("Q&A")
        template = "gotan/cms/blocks/qa_block.html"


class QuoteBlock(blocks.StructBlock):
    profile_image = ImageBlock(required=True)
    signature_image = ImageBlock(required=True)
    quote = blocks.TextBlock()

    class Meta:
        template = "gotan/cms/blocks/quote_block.html"
        label = _("Quote")


class DownloadPdfBlock(blocks.StructBlock):
    pdf_file = DocumentChooserBlock(required=True, help_text=_("PDF Document to be downloaded"))
    button_label = blocks.CharBlock(max_length=50, required=True)

    class Meta:
        template = "gotan/cms/blocks/download_pdf_block.html"
        label = _("Download PDF")


class InternalLinkStructValue(blocks.StructValue):
    # When a page is removed, and the admin did not fill in a link_text then the empty string will be returned.
    # This is done so that the footer will still look okay.
    @property
    def link_text_value(self):
        if self.get("link_text"):
            return self["link_text"]
        elif self.get("page"):
            return self["page"].title
        else:
            return ""


class InternalLinkBlock(blocks.StructBlock):
    link_text = blocks.CharBlock(
        required=False, help_text=_("If there is no text filled in, the title of the page will be used.")
    )
    page = blocks.PageChooserBlock()

    class Meta:
        label = _("Link")
        value_class = InternalLinkStructValue


class ContactColumn(blocks.StructBlock):
    title = blocks.CharBlock()
    email = blocks.EmailBlock()
    phone = blocks.CharBlock()

    class Meta:
        template = "gotan/cms/blocks/footer_contact_column.html"
        label = _("Contact")


class SocialColumn(blocks.StructBlock):
    title = blocks.CharBlock()
    tiktok_url = blocks.URLBlock(required=False)
    youtube_url = blocks.URLBlock(required=False)
    twitter_url = blocks.URLBlock(required=False)
    instagram_url = blocks.URLBlock(required=False)
    pinterest_url = blocks.URLBlock(required=False)

    class Meta:
        template = "gotan/cms/blocks/social_column.html"
        label = _("Social")


class FooterColumnContainer(blocks.StructBlock):
    columns = blocks.StreamBlock([("Contact", ContactColumn()), ("Social", SocialColumn())])

    class Meta:
        template = "gotan/cms/blocks/footer_column_container.html"
        label = _("Footer column")


class ProfileBlock(blocks.StructBlock):
    profile_image = ImageBlock(required=True)
    name = blocks.CharBlock()
    table = blocks.ListBlock(
        blocks.StructBlock(
            [
                ("key", blocks.CharBlock(help_text=_("Example: Age, Favorite food"))),
                ("value", blocks.CharBlock(help_text=_("Example: 44, Rendang"))),
            ],
        )
    )

    class Meta:
        template = "gotan/cms/blocks/profile_block.html"
        label = _("Profile")


class BaseImageTextBlock(blocks.StructBlock):
    layout = blocks.ChoiceBlock(
        choices=BLOCK_LAYOUT,
        default=BLOCK_LAYOUT_DEFAULT,
        required=True,
        help_text=_("If right orientated is chosen the image will be on the left and the text on the right"),
    )
    image = ImageBlock(required=True)
    subtitle = blocks.CharBlock(required=False)
    title = blocks.CharBlock(required=True)
    text = blocks.RichTextBlock(features=RICHTEXT_SIMPLE_FEATURES)
    cta = blocks.PageChooserBlock(
        required=False, help_text=_("If there is no page chosen then the button wil not be shown.")
    )
    cta_text = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text=_("If you choose a page, and no CTA text is filled in it will fall back on the page title."),
    )


class StorytellingBlock(BaseImageTextBlock):
    class Meta:
        value_class = CtaStructValue
        template = "gotan/cms/blocks/storytelling_block.html"
        label = _("Storytelling")


class ImageTextBlock(BaseImageTextBlock):
    class Meta:
        value_class = CtaStructValue
        template = "gotan/cms/blocks/image_text_block.html"
        label = _("Image Text")


class TimeLineItemBlock(blocks.StructBlock):
    subtitle = blocks.CharBlock(max_length=10, help_text=_("This is used on the timeline it self."), required=False)
    title = blocks.CharBlock(required=True)
    text = blocks.RichTextBlock(features=RICHTEXT_SIMPLE_FEATURES)
    image = ImageBlock(required=True)
    picture_text = blocks.TextBlock(help_text=_("Text to explain the picture."), required=False)

    class Meta:
        template = "gotan/cms/blocks/timeline_block.html"
        label = _("Timeline Item")


class RelatedStructValue(blocks.StructValue):
    @property
    def theme_value(self):
        return self["page"].specific.page_theme

    @property
    def image_value(self):
        return self["image"] if self.get("image") else self["page"].specific.image

    @property
    def title_value(self):
        return self["title"] if self.get("title") else self["page"].specific.title

    @property
    def label_value(self):
        return self["label"] if self.get("label") else self["page"].specific.label


class BaseRelatedPageBlock(blocks.StructBlock):
    image = ImageBlock(help_text=_("If nothing is filled in it will pick the image from the page"), required=False)
    title = blocks.CharBlock(
        help_text=_("If nothing is filled in, the title from the page will be shown"), required=False
    )
    label = blocks.CharBlock(
        help_text=_("If nothing is filled in, the label from the page will be shown"), required=False
    )


class RelatedPageBlock(BaseRelatedPageBlock):
    page = blocks.PageChooserBlock(page_type=["cms.ArticlePage", "cms.TimelinePage", "cms.StoryPage"], required=True)

    class Meta:
        label = _("Related Pages")
        value_class = RelatedStructValue


class RelatedPagesBlock(blocks.StructBlock):
    title = blocks.CharBlock()
    pages = blocks.StreamBlock([("pages", RelatedPageBlock())], min_num=2, max_num=3)

    class Meta:
        template = "gotan/cms/blocks/related_pages_block.html"
        label = _("Related pages")


class RelatedRecipeBlock(BaseRelatedPageBlock):
    page = blocks.PageChooserBlock(page_type=["recipes.RecipeDetail"], required=True)

    class Meta:
        label = _("Related Recipe")
        value_class = RelatedStructValue


class RelatedRecipesBlock(blocks.StructBlock):
    title = blocks.CharBlock()
    recipes = blocks.StreamBlock([("recipes", RelatedRecipeBlock())], min_num=2, max_num=3)

    class Meta:
        template = "gotan/cms/blocks/related_recipes_block.html"
        label = _("Related Recipes")


class EmbeddedFormBlock(blocks.StructBlock):
    url = blocks.CharBlock()

    class Meta:
        template = "gotan/cms/blocks/embedded_form_block.html"
        label = _("Embedded form")


class DidYouKnowBlock(blocks.StructBlock):
    text = blocks.CharBlock(required=True)
    image = ImageBlock(required=False)
    cta = blocks.PageChooserBlock(required=False)
    cta_text = blocks.CharBlock(
        max_length=255,
        required=False,
        help_text=_("If you choose a page, and no CTA text is filled in it will fall back on the page title."),
    )

    class Meta:
        value_class = CtaStructValue
        template = "gotan/cms/blocks/did_you_know.html"
        label = _("Did you know?")
