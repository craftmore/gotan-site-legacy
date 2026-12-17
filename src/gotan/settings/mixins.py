import os
from importlib.metadata import version

import requests
import sentry_sdk
from sentry_sdk.integrations.django import DjangoIntegration


class WagtailMixin:
    """Wagtail specific settings."""

    WAGTAIL_SITE_NAME = 'gotan'

    @property
    def INSTALLED_APPS(self):
        return [
            'wagtail.contrib.forms',
            'wagtail.contrib.redirects',
            'wagtail.contrib.settings',
            'wagtail.embeds',
            'wagtail.sites',
            'wagtail.users',
            'wagtail.snippets',
            'wagtail.documents',
            'wagtail.images',
            'wagtail.search',
            'wagtail.admin',
            'wagtail',
            'modelcluster',
            'taggit',
            'wagtail_localize',
            'wagtail_localize.locales',
            'wagtail.contrib.search_promotions',
        ] + super().INSTALLED_APPS

    @property
    def MIDDLEWARE(self):
        return [
            'wagtail.contrib.legacy.sitemiddleware.SiteMiddleware',
            'wagtail.contrib.redirects.middleware.RedirectMiddleware',
        ] + super().MIDDLEWARE


class AWSMixin:
    #: Global AWS Settings
    AWS_REGION = os.getenv('AWS_REGION', 'eu-west-1')

    #: AWS S3 file storage settings
    @property
    def AWS_S3_CUSTOM_DOMAIN(self):
        if self.AWS_STORAGE_BUCKET_NAME:
            return '{}.s3.amazonaws.com'.format(self.AWS_STORAGE_BUCKET_NAME)
        return ''

    @property
    def STORAGES(self):
        STORAGES = super().STORAGES
        STORAGES['default'] = {'BACKEND': 'storages.backends.s3.S3Storage'}
        return STORAGES

    @property
    def INSTALLED_APPS(self):
        return super().INSTALLED_APPS + [
            'storages',
        ]

    #: AWS SES e-mail settings
    @property
    def AWS_SES_REGION_ENDPOINT(self):
        return 'email.{}.amazonaws.com'.format(self.AWS_SES_REGION_NAME)

    @property
    def ALLOWED_HOSTS(self):
        try:
            self.__aws_ecs_host_ip
        except AttributeError:
            try:
                # IP of the ECS agent, for healthcheck whitelisting
                # https://docs.aws.amazon.com/AWSEC2/latest/UserGuide/ec2-instance-metadata.html
                # Tried to put this on a class instead of instance var instead, but Python doesn't seem to respect the
                # true generality of a Class and basically creates a version of the class for each import, so no
                # reusability of static vars...
                # At least this reduces the amount of times this function gets called during Django init...
                url = 'http://169.254.169.254/latest/meta-data/local-ipv4'
                self.__aws_ecs_host_ip = requests.get(url, timeout=1).text
            except requests.exceptions.RequestException:
                self.__aws_ecs_host_ip = "noooone"

        return [self.__aws_ecs_host_ip] if self.__aws_ecs_host_ip else []

    AWS_SES_REGION_NAME = os.getenv('AWS_REGION', 'eu-west-1')

    EMAIL_BACKEND = 'django_ses.SESBackend'


class SentryMixin:
    """Sentry specific settings."""

    SENTRY_PUBLIC_KEY = os.environ.get('SENTRY_PUBLIC_KEY', None)
    SENTRY_PRIVATE_KEY = os.environ.get('SENTRY_PRIVATE_KEY', None)
    SENTRY_PROJECT_ID = os.environ.get('SENTRY_PROJECT_ID', None)

    @classmethod
    def post_setup(cls):
        """Sentry initialization"""
        super().post_setup()
        sentry_sdk.init(
            dsn='https://{public_key}:{private_key}@sentry.lukkien.com/{project_id}'.format(
                public_key=cls.SENTRY_PUBLIC_KEY, private_key=cls.SENTRY_PRIVATE_KEY, project_id=cls.SENTRY_PROJECT_ID
            ),
            integrations=[DjangoIntegration()],
            release=version('gotan'),
        )
