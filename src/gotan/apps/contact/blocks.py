from django.conf import settings
from django.core.files.uploadedfile import UploadedFile
from django.core.mail import EmailMessage
from django.template.loader import render_to_string
from django.utils.translation import gettext_lazy as _
from formation.blocks import BaseFormBlock, SelectFieldBlock, SubmitButtonBlock
from wagtail.blocks import BooleanBlock, CharBlock, EmailBlock, RichTextBlock, StreamBlock, StructBlock, TextBlock

from gotan.lib.fieldblocks import (
    BooleanFieldBlock,
    EmailFieldBlock,
    FileFieldBlock,
    TextareaFieldBlock,
    TextFieldBlock,
)

from .models import ContactFormSubmission


class SingleColumnFieldContainer(StreamBlock):
    class Meta:
        template = 'gotan/contact/blocks/single_column_container.html'


class DoubleColumnFieldContainer(StructBlock):
    left_column = StreamBlock()
    right_column = StreamBlock()

    class Meta:
        template = 'gotan/contact/blocks/double_column_container.html'


class ContactFormBlock(BaseFormBlock):
    send_emails_to = EmailBlock()
    thank_you_message = CharBlock()

    FIELD_SPEC = [
        ('text', TextFieldBlock()),
        ('textarea', TextareaFieldBlock()),
        ('select', SelectFieldBlock()),
        ('email', EmailFieldBlock()),
        ('check', BooleanFieldBlock()),
        ('submit_button', SubmitButtonBlock()),
        ('rich_text', RichTextBlock(features=['bold', 'italic'])),
        ('file', FileFieldBlock()),
        (
            'double_column',
            DoubleColumnFieldContainer(
                [
                    (
                        'left_column',
                        StreamBlock(
                            [
                                ('text', TextFieldBlock()),
                            ]
                        ),
                    ),
                    (
                        'right_column',
                        StreamBlock(
                            [
                                ('text', TextFieldBlock()),
                            ]
                        ),
                    ),
                ]
            ),
        ),
    ]

    fields = StreamBlock(
        [
            ('single_column', SingleColumnFieldContainer(FIELD_SPEC)),
            (
                'double_column',
                DoubleColumnFieldContainer(
                    [
                        ('left_column', StreamBlock(FIELD_SPEC)),
                        ('right_column', StreamBlock(FIELD_SPEC)),
                    ]
                ),
            ),
        ],
        help_text=_(
            "For the form to work the following fields are necessary:<br />"
            "<br />"
            "- Add Text field with the name 'name'.<br />"
            "- Add Email field with the name 'email'.<br />"
            "- Add Check field with the name 'optin'."
        ),
    )

    mandatory_field_blocks = [
        ('name', TextFieldBlock),
        ('email', EmailFieldBlock),
        ('optin', BooleanFieldBlock),
    ]

    class Meta:
        template = 'gotan/contact/form.html'

    def _send_email(self, name, email, data, email_to, uploaded_files):
        email = EmailMessage(
            "Message sent",
            render_to_string(
                'gotan/contact/email/sent.txt',
                {
                    'name': name,
                    'email': email,
                    'uploaded_files': uploaded_files,
                    'additional_fields': data,
                },
            ),
            settings.DEFAULT_FROM_ADDRESS,
            [email_to],
            attachments=[(v.name, v.read(), v.content_type) for k, v in uploaded_files.items()],
        )
        email.send()

    def _save_submission(self, form_name, name, email, has_attachments):
        ContactFormSubmission.objects.create(
            form_name=form_name,
            name=name,
            email=email,
            has_attachments=has_attachments,
        )

    def form_valid(self, request, value, form):
        name = form.cleaned_data.pop('name')
        email = form.cleaned_data.pop('email')

        email_to = value['send_emails_to']
        form_name = value['form_name']

        uploaded_files = {}
        for k, v in form.cleaned_data.items():
            if isinstance(v, UploadedFile):
                uploaded_files[k] = form.cleaned_data[k]
        for k in uploaded_files:
            form.cleaned_data.pop(k)

        self._send_email(name, email, form.cleaned_data, email_to, uploaded_files)
        self._save_submission(form_name, name, email, bool(uploaded_files))


class ContactFormContainerBlock(StructBlock):
    two_column = BooleanBlock(help_text=_("places intro content next to the form"), required=False, default=False)
    tagline = CharBlock()
    title = CharBlock()
    text = TextBlock()
    contact_form = StreamBlock(
        [
            ('form', ContactFormBlock()),
        ],
        min_num=1,
        max_num=1,
    )

    class Meta:
        template = 'gotan/contact/formcontainer.html'
