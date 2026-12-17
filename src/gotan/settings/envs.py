import os
import uuid
from importlib.metadata import version

from . import mixins
from .defaults import Defaults


class Base(mixins.WagtailMixin, Defaults):
    WITH_DEBUG_URLS = False

    @property
    def STATIC_ROOT(self):
        return os.path.join(self.BASE_DIR, 'public', 'static')

    @property
    def MEDIA_ROOT(self):
        return os.path.join(self.BASE_DIR, 'public', 'media')

    @property
    def STATIC_URL(self):
        static_url = '/static/{}/'
        if self.WITH_DEBUG_URLS:
            return static_url.format(uuid.uuid4())
        return static_url.format(version('gotan'))

    MEDIA_URL = '/media/'


class BaseDevelopment(Base):
    BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    DEBUG = True
    WITH_DEBUG_URLS = True

    EMAIL_PORT = 1025

    SECRET_KEY = 'CHANGEME!!'
    SECURE_SSL_REDIRECT = False

    INTERNAL_IPS = ['127.0.0.1']
    DEBUG_TOOLBAR_ENABLED = False
    DEBUG_TOOLBAR_PANELS = [
        'debug_toolbar.panels.versions.VersionsPanel',
        'debug_toolbar.panels.timer.TimerPanel',
        'debug_toolbar.panels.settings.SettingsPanel',
        # 'debug_toolbar.panels.headers.HeadersPanel',
        'debug_toolbar.panels.request.RequestPanel',
        'debug_toolbar.panels.sql.SQLPanel',
        # 'debug_toolbar.panels.staticfiles.StaticFilesPanel',
        # 'debug_toolbar.panels.templates.TemplatesPanel',
        'debug_toolbar.panels.cache.CachePanel',
        'debug_toolbar.panels.signals.SignalsPanel',
        # 'debug_toolbar.panels.logging.LoggingPanel',
        'debug_toolbar.panels.redirects.RedirectsPanel',
        # 'debug_toolbar.panels.profiling.ProfilingPanel',
    ]

    @property
    def TEMPLATES(self):
        templates = super().TEMPLATES
        templates[0]['OPTIONS']['debug'] = True
        return templates

    @property
    def INSTALLED_APPS(self):
        apps = ['whitenoise.runserver_nostatic']
        if self.DEBUG_TOOLBAR_ENABLED:
            apps.insert(0, 'debug_toolbar')
        return apps + super().INSTALLED_APPS

    @property
    def MIDDLEWARE(self):
        middleware = super().MIDDLEWARE
        if self.DEBUG_TOOLBAR_ENABLED:
            middleware.insert(0, 'debug_toolbar.middleware.DebugToolbarMiddleware')
        return middleware


class Tox(BaseDevelopment):
    DEBUG = False
    WITH_DEBUG_URLS = False
    DEBUG_TOOLBAR_ENABLED = False


class Testing(mixins.AWSMixin, mixins.SentryMixin, Base):
    @property
    def ALLOWED_HOSTS(self):
        return super().ALLOWED_HOSTS + ['tst.go-tan-website.lukkien.com', 'tst.go-tan.eu']

    AWS_STORAGE_BUCKET_NAME = 'go-tan-website-tst-media'
    WITH_DEBUG_URLS = True
    SEND_SUBMISSION_OVERVIEW_TO = 'testdevices@lukkien.com'


class Acceptance(mixins.AWSMixin, mixins.SentryMixin, Base):
    @property
    def ALLOWED_HOSTS(self):
        return super().ALLOWED_HOSTS + ['acc.go-tan-website.lukkien.com', 'acc.go-tan.eu']

    AWS_STORAGE_BUCKET_NAME = 'go-tan-website-acc-media'
    PIM_API_KEY = 'dcd3dfa176daba7d81f4cbbc80fd4587'

    DEFAULT_FROM_ADDRESS = 'info@go-tan.nl'

    WAGTAIL_ENABLE_UPDATE_CHECK = False


class Production(mixins.AWSMixin, mixins.SentryMixin, Base):
    @property
    def ALLOWED_HOSTS(self):
        return super().ALLOWED_HOSTS + ['prd.go-tan-website.lukkien.com', '.go-tan.com']

    AWS_STORAGE_BUCKET_NAME = 'go-tan-website-prd-media'
    PIM_API_KEY = 'dcd3dfa176daba7d81f4cbbc80fd4587'

    DEFAULT_FROM_ADDRESS = 'info@go-tan.nl'

    WAGTAIL_ENABLE_UPDATE_CHECK = False
