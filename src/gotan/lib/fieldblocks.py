from django import forms
from django.forms.utils import ErrorList
from django.utils.translation import gettext as _
from formation.blocks import fields as base
from wagtail import blocks
from wagtail.blocks.struct_block import StructBlockValidationError


class EmailFieldBlock(base.EmailFieldBlock):
    placeholder = blocks.CharBlock(required=False)
    help_text = blocks.CharBlock(required=False)

    def get_field(self, value, field_kwargs):
        field_kwargs['widget'] = forms.TextInput(
            attrs={'placeholder': value['placeholder'], 'help_text': value['help_text']}
        )

        return forms.EmailField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/email_field.html'
        icon = 'mail'


class TextFieldBlock(base.TextFieldBlock):
    placeholder = blocks.CharBlock(required=False)
    help_text = blocks.CharBlock(required=False)

    def get_field(self, value, field_kwargs):
        field_kwargs['widget'] = forms.TextInput(
            attrs={'placeholder': value['placeholder'], 'help_text': value['help_text']}
        )

        return forms.CharField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/text_field.html'
        icon = 'openquote'


class FileFieldBlock(base.FileFieldBlock):
    placeholder = blocks.CharBlock(required=False)
    help_text = blocks.CharBlock(required=False)

    def get_field(self, value, field_kwargs):
        field_kwargs['widget'] = forms.FileInput(
            attrs={'placeholder': value['placeholder'], 'help_text': value['help_text']}
        )

        return forms.FileField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/file_field.html'
        icon = 'openquote'


class IntegerFieldBlock(base.IntegerFieldBlock):
    placeholder = blocks.CharBlock(required=False)
    help_text = blocks.CharBlock(required=False)

    def get_field(self, value, field_kwargs):
        field_kwargs['widget'] = forms.NumberInput(
            attrs={'placeholder': value['placeholder'], 'help_text': value['help_text']}
        )

        return forms.IntegerField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/integer_field.html'
        icon = 'openquote'


class TextareaFieldBlock(base.TextareaFieldBlock):
    placeholder = blocks.CharBlock(required=False)
    help_text = blocks.CharBlock(required=False)

    def get_field(self, value, field_kwargs):
        field_kwargs['widget'] = forms.Textarea(
            attrs={'placeholder': value['placeholder'], 'help_text': value['help_text']}
        )

        return forms.CharField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/textarea_field.html'
        icon = 'openquote'


class BooleanFieldBlock(base.BooleanFieldBlock):
    text = blocks.RichTextBlock(required=False, features=['bold', 'italic', 'link', 'document-link'])
    label = blocks.CharBlock(required=False)

    def clean(self, value):
        results = super().clean(value)

        label = value.get('label', '')
        text = value.get('text', '')

        if not label and not text:
            error_list = ErrorList(
                [
                    _("This block should have either a text or a label"),
                ]
            )
            errors = {'label': error_list}
            raise StructBlockValidationError(errors)

        return results

    def get_field(self, value, field_kwargs):

        return forms.BooleanField(label=value['label'], **field_kwargs)

    class Meta:
        template = 'formation/blocks/boolean_field.html'
        icon = 'check'


class TwoColumnTextFieldBlock(blocks.StructBlock):
    left_field = TextFieldBlock()
    right_field = TextFieldBlock()

    class Meta:
        template = 'formation/blocks/two_column_text_field.html'
        icon = 'openquote'
