#!/usr/bin/env python
import os
import sys


if __name__ == "__main__":
    if os.environ.get('ENVIRONMENT_SETTINGS'):
        from gotan.lib import utils  # noqa isort:skip
        utils.read_env(os.environ['ENVIRONMENT_SETTINGS'])

    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'gotan.settings')
    os.environ.setdefault('DJANGO_CONFIGURATION', 'Development')

    from configurations.management import execute_from_command_line  # noqa isort:skip

    execute_from_command_line(sys.argv)
