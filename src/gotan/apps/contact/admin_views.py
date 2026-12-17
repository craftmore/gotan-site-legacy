from wagtail.admin.viewsets.model import ModelViewSet

from .models import ContactFormSubmission


class ContactFormSubmissionViewSet(ModelViewSet):
    model = ContactFormSubmission
    icon = "mail"
    menu_label = "Contact"
    menu_name = "contact_forms"
    menu_order = 500
    add_to_admin_menu = True
    add_to_settings_menu = False
    add_to_snippets_menu = False

    form_fields = ["form_name", "name", "email", "has_attachments"]

    list_export = ["timestamp", "form_name", "name", "email", "has_attachments"]
    export_filename = "contact_form_submissions"
