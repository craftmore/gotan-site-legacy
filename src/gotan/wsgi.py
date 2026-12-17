import os

from wsgi_basic_auth import BasicAuth

if os.environ.get('ENVIRONMENT_SETTINGS'):
    from .lib import utils  # noqa isort:skip

    utils.read_env(os.environ['ENVIRONMENT_SETTINGS'])

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gotan.settings')
os.environ.setdefault('DJANGO_CONFIGURATION', 'Development')
os.environ.setdefault('WSGI_AUTH_EXCLUDE_PATHS', '/healthcheck/;/static/')

from configurations.wsgi import get_wsgi_application  # noqa isort:skip

application = BasicAuth(get_wsgi_application())
