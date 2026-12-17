from django.apps import apps


class HeaderEnabledClassLibrary:
    _classes = []

    def _get_classes(self):
        from gotan.apps.cms.models import AbstractBasePage

        return [model for model in apps.get_models() if AbstractBasePage in model.__bases__]

    @property
    def page_classes(self):
        if not self._classes:
            self._classes = self._get_classes()
        return self._classes


class_library = HeaderEnabledClassLibrary()
