import json
import os
from importlib.resources import files


def dist_file(*paths):
    """Get filepath within our application package."""
    filename = files('gotan').joinpath(*paths)
    return os.path.realpath(filename)


def read_env(value):
    """
    Parses a general project environment variable in json string
    and set them to its value for the environemnt
    """
    try:
        env_settings = json.loads(value)
    except ValueError:
        env_settings = {}

    for key, value in env_settings.items():
        os.environ.setdefault(key, value)
