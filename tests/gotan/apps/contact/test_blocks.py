from unittest import mock

import pytest
from django.core.files.uploadedfile import SimpleUploadedFile
from django_ses import SESBackend

from gotan.apps.contact.blocks import ContactFormBlock

SES_RESPONSE = {'MessageId': 'msg-1', 'ResponseMetadata': {'RequestId': 'req-1'}}


@pytest.fixture
def ses_connection(settings, monkeypatch):
    """Route e-mail through the real django-ses backend, but give it a fake boto3
    client so nothing leaves the machine. Message building still runs for real."""
    settings.EMAIL_BACKEND = 'django_ses.SESBackend'
    settings.AWS_SES_FROM_EMAIL = 'info@go-tan.nl'
    settings.AWS_SES_REGION_NAME = 'eu-west-1'
    settings.AWS_SES_REGION_ENDPOINT = 'email.eu-west-1.amazonaws.com'
    settings.AWS_ACCESS_KEY_ID = 'test'
    settings.AWS_SECRET_ACCESS_KEY = 'test'
    settings.AWS_SES_AUTO_THROTTLE = 0  # skip the get_send_quota() round trip

    connection = mock.Mock()
    connection.send_raw_email.return_value = SES_RESPONSE
    connection.send_email.return_value = SES_RESPONSE
    connection.get_send_quota.return_value = {'Max24HourSend': 1000, 'MaxSendRate': 10, 'SentLast24Hours': 0}

    def fake_open(self):
        self.connection = connection
        return True

    monkeypatch.setattr(SESBackend, 'open', fake_open)
    return connection


def _send(uploaded_files):
    ContactFormBlock()._send_email(
        name='1',
        email='consument@example.com',
        data={'Wat betreft de klacht': 'test'},
        email_to='klachten@example.com',
        uploaded_files=uploaded_files,
    )


class TestContactFormBlockSendEmail:
    """Regression: django-ses < 4.6 calls ``message().as_bytes(linesep=...)``, which
    Django 6.0's e-mail API no longer accepts. Every valid contact form submission
    then crashed with a 500 after validation, so the complaint form appeared to hang."""

    def test_send_email_through_ses_backend(self, ses_connection):
        _send({})

        assert ses_connection.send_raw_email.call_count + ses_connection.send_email.call_count == 1

    def test_send_email_with_attachment_through_ses_backend(self, ses_connection):
        upload = SimpleUploadedFile('foto.jpg', b'\xff\xd8\xff', content_type='image/jpeg')

        _send({'Bijlages toevoegen': upload})

        assert ses_connection.send_raw_email.call_count + ses_connection.send_email.call_count == 1
