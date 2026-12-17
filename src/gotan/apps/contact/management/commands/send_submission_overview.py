from tempfile import NamedTemporaryFile

from django.conf import settings
from django.core.mail import EmailMessage
from django.core.management.base import BaseCommand
from django.utils.timezone import now
from django.utils.translation import gettext as _
from openpyxl import Workbook

from gotan.apps.contact.models import ContactFormSubmission

SEND_OVERVIEW_TO = settings.SEND_SUBMISSION_OVERVIEW_TO


def export_form_submissions():
    workbook = Workbook()
    sheet = workbook["Sheet"]
    column_names = [
        "form_name",
        "timestamp",
        "name",
        "email",
        "has_attachments",
    ]
    for col, col_name in enumerate(column_names, start=1):
        cell = sheet.cell(row=1, column=col)
        cell.value = col_name
    for row, submission in enumerate(ContactFormSubmission.objects.all(), start=2):
        for col, col_name in enumerate(column_names, start=1):
            cell = sheet.cell(row=row, column=col)
            cell.value = str(getattr(submission, col_name))
    with NamedTemporaryFile() as tempfile:
        workbook.save(tempfile.name)
        tempfile.seek(0)
        data = tempfile.read()
    return data


class Command(BaseCommand):
    def handle(self, *args, **options):
        if not SEND_OVERVIEW_TO:
            return
        timestamp = now()

        exported_data = export_form_submissions()
        email = EmailMessage(
            _("Go-Tan.nl contact form overview"),
            _("overview sent: ") + str(timestamp.date()),
            settings.DEFAULT_FROM_ADDRESS,
            [settings.SEND_SUBMISSION_OVERVIEW_TO],
        )
        email.attach(
            "overview.xlsx", exported_data, "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )
        email.send()
