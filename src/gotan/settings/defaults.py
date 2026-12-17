import os

from configurations import Configuration, values
from django.utils.translation import gettext_lazy as _

# Youtube no longer supports http endpointanymore we overwrite to use https instead.
CUSTOM_YOUTUBE_PROVIDER = {
    "endpoint": "https://www.youtube.com/oembed",
    "urls": [
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/watch.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/v/.+$',
        r'^http(?:s)?://youtu\.be/.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/user/.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/[^#?/]+#[^#?/]+/.+$',
        r'^http(?:s)?://m\.youtube\.com/index.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/profile.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/view_play_list.+$',
        r'^http(?:s)?://(?:[-\w]+\.)?youtube\.com/playlist.+$',
    ],
}


class Defaults(Configuration):
    """Base settings object, settings in this class will be shared
    over all different environments.

    """

    BASE_DIR = '/opt/gotan/'
    PACKAGE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

    DEBUG = False

    DATABASES = values.DatabaseURLValue('pgsql://127.0.0.1/gotan')
    WAGTAILADMIN_BASE_URL = 'https://www.go-tan.com'
    DEFAULT_AUTO_FIELD = 'django.db.models.BigAutoField'

    INSTALLED_APPS = [
        'modeltranslation',
        'django.contrib.admin',
        'django.contrib.auth',
        'django.contrib.contenttypes',
        'django.contrib.sessions',
        'django.contrib.messages',
        'django.contrib.sitemaps',
        'django.contrib.staticfiles',
        # Required from Django 6.0 to use ArrayField / SearchVectorField (postgres.E005).
        'django.contrib.postgres',
        'wagtail_app_pages',
        'generic_chooser',
        'gotan',
        'gotan.apps.users',
        'gotan.apps.cms',
        'gotan.apps.recipes',
        'gotan.apps.faq',
        'gotan.apps.products',
        'gotan.apps.search',
        'gotan.apps.contact',
        'formation',
    ]

    MIDDLEWARE = [
        'django.middleware.http.ConditionalGetMiddleware',
        'django.middleware.security.SecurityMiddleware',
        'whitenoise.middleware.WhiteNoiseMiddleware',
        'django.contrib.sessions.middleware.SessionMiddleware',
        'django.middleware.common.CommonMiddleware',
        'django.middleware.csrf.CsrfViewMiddleware',
        'django.contrib.auth.middleware.AuthenticationMiddleware',
        'django.contrib.messages.middleware.MessageMiddleware',
        'django.middleware.clickjacking.XFrameOptionsMiddleware',
        'django.middleware.http.ConditionalGetMiddleware',
        'django.middleware.locale.LocaleMiddleware',
        'gotan.middleware.LocaleMiddleware',
    ]

    ROOT_URLCONF = 'gotan.urls'

    SECRET_KEY = values.SecretValue()

    @property
    def TEMPLATES(self):
        return [
            {
                'BACKEND': 'django.template.backends.django.DjangoTemplates',
                'DIRS': [
                    os.path.join(self.BASE_DIR, 'templates'),
                ],
                'APP_DIRS': True,
                'OPTIONS': {
                    'context_processors': [
                        'django.template.context_processors.debug',
                        'django.template.context_processors.request',
                        'django.contrib.auth.context_processors.auth',
                        'django.contrib.messages.context_processors.messages',
                        'wagtail_app_pages.context_processors.parent_page',
                        'gotan.context_processors.get_header_pages',
                    ],
                },
            },
        ]

    @property
    def LOCALE_PATHS(self):
        return [f'{self.PACKAGE_DIR}/locale']

    WSGI_APPLICATION = 'gotan.wsgi.application'

    AUTH_USER_MODEL = 'users.User'

    AUTH_PASSWORD_VALIDATORS = [
        {'NAME': 'django.contrib.auth.password_validation.UserAttributeSimilarityValidator'},
        {'NAME': 'django.contrib.auth.password_validation.MinimumLengthValidator'},
        {'NAME': 'django.contrib.auth.password_validation.CommonPasswordValidator'},
        {'NAME': 'django.contrib.auth.password_validation.NumericPasswordValidator'},
    ]

    LANGUAGE_CODE = 'en'
    TIME_ZONE = 'Europe/Amsterdam'

    WAGTAIL_CONTENT_LANGUAGES = LANGUAGES = [
        ('en', _("English")),
        ('nl', _("Dutch")),
        ('fr', _("French")),
        ('no', _("Norwegian")),
        ('fi', _("Finnish")),
        ('da', _("Danish")),
        ('es', _("Spanish")),
        ('nl-be', _("Dutch (BE)")),
        ('fr-be', _("French (BE)")),
        ('sv', _("Swedish")),
        ('de', _("German")),
        ('it', _("Italian")),
    ]

    USE_I18N = True
    USE_L10N = True
    USE_TZ = True

    SECURE_SSL_REDIRECT = True
    SECURE_REDIRECT_EXEMPT = [r'^healthcheck/']
    SECURE_BROWSER_XSS_FILTER = True
    SECURE_CONTENT_TYPE_NOSNIFF = True

    WAGTAILEMBEDS_FINDERS = [
        {
            'class': 'wagtail.embeds.finders.oembed',
            'providers': [CUSTOM_YOUTUBE_PROVIDER],
        }
    ]
    MODELTRANSLATION_CUSTOM_FIELDS = ('ArrayField',)

    @property
    def PIM_API_CONFIG(self):
        return {
            'API_KEY': getattr(self, 'PIM_API_KEY', '6ee340339b62a1a777efffb7c90713f7'),
            'API_URL': 'https://apieuw.productmarketingcloud.com/',
            'API_VERSION': 'v1.0.0',
            'CHANNELS': {
                'foodservice': {
                    'en': 4087,
                    'nl': 4086,
                    'nl-be': 6365,
                    'fr-be': 6365,
                    'da': 6368,
                    'fi': 6371,
                    'fr': 6366,
                    'no': 6378,
                    'se': 6374,
                    'es': 6376,
                },
                'retail': {
                    'en': 4083,
                    'nl': 4056,
                    'nl-be': 6367,
                    'fr-be': 6367,
                    'da': 6369,
                    'fi': 6372,
                    'fr': 6370,
                    'no': 6379,
                    'se': 6375,
                    'es': 6377,
                },
            },
            'LANGUAGE_CODE_LOOKUP': {
                'nl-be': 'nl-BE',
                'fr-be': 'fr-BE',
                'se': 'sv',  # PIM uses different language code between translation and channel name, for some reason
            },
            'PIM_LANGUAGE_TO_DB_LANGUAGE_MAPPING': {
                'se': 'sv',
            },
            'CHANNEL_THEMES': {
                'foodservice': 'professional',
                'retail': 'main',
            },
            'ALLERGEN_THRESHOLD': 14,  # only import the first N listed allergens
        }

    WAGTAIL_I18N_ENABLED = True
    MIGRATION_MODULES = {
        'formation': 'formation_migrations',
    }

    DEFAULT_FROM_ADDRESS = 'testdevices@lukkien.com'
    SEND_SUBMISSION_OVERVIEW_TO = None
