import re

from django.conf import settings
from django.db import models
from django.utils.translation import gettext_lazy as _
from modelcluster.models import ClusterableModel
from wagtail.admin.panels import FieldPanel, MultiFieldPanel
from wagtail.fields import RichTextField
from wagtail.search import index

from gotan.lib.helpers import LanguagePanelInterface


class Category(models.Model):
    title = models.CharField(max_length=225)

    edit_handler = LanguagePanelInterface(
        translatable_fields=[
            ('title', FieldPanel),
        ]
    )

    def __str__(self):
        return self.title

    class Meta:
        verbose_name_plural = _("Categories")


class FaqItem(index.Indexed, ClusterableModel):
    category = models.ForeignKey(Category, related_name='Category', on_delete=models.SET_NULL, null=True)
    question = models.TextField(_("Question"))
    answer = RichTextField(_("Answer"))
    ordering = models.IntegerField(_("Ordering"))

    edit_handler = LanguagePanelInterface(
        general_panels=[
            MultiFieldPanel(
                children=[
                    FieldPanel('ordering'),
                    FieldPanel('category'),
                ],
            )
        ],
        translatable_fields=[
            ('question', FieldPanel),
            ('answer', FieldPanel),
        ],
    )

    def answer_value(self):
        return self.strip_tag_without_spaces(getattr(self, f'answer_{settings.LANGUAGE_CODE}'))

    answer_value.short_description = _("Answer")

    def question_value(self):
        return self.strip_tag_without_spaces(getattr(self, f'question_{settings.LANGUAGE_CODE}'))

    question_value.short_description = _("Question")

    def strip_tag_without_spaces(self, text_to_strip):
        return re.sub('<[^<]+?>', '', text_to_strip)

    search_fields = [
        index.SearchField('question', boost=10),
        index.SearchField('answer', boost=10),
    ]

    def __str__(self):
        return self.question

    class Meta:
        ordering = ['ordering']
