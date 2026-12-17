from .envs import Acceptance, BaseDevelopment, Production, Testing, Tox  # noqa

try:
    from .local import LocalSettings  # isort:skip
except ImportError:
    Development = BaseDevelopment
else:

    class Development(LocalSettings, BaseDevelopment):
        pass
