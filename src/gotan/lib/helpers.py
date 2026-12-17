from django.conf import settings
from django.forms import Widget
from modeltranslation.utils import build_localized_fieldname
from wagtail.admin.panels import FieldPanel, ObjectList, TabbedInterface


class LanguagePanelInterface(TabbedInterface):
    def __init__(self, general_panels=[], translatable_fields=[], **kwargs):
        if general_panels or translatable_fields:
            panels = []
            language_codes = []

            if general_panels:
                language_codes.append(None)
                panels.append(ObjectList(general_panels, heading='general'))

            for code, label in settings.LANGUAGES:
                language_codes.append(code)
                language_panels = [
                    _class(build_localized_fieldname(fieldname, code)) for fieldname, _class in translatable_fields
                ]
                panels.append(ObjectList(language_panels, label))

            kwargs['children'] = panels
        super().__init__(**kwargs)


class ReadOnlyWidget(Widget):
    def render(self, name, value, attrs=None, renderer=None):
        return str(value)


class ReadOnlyFieldPanel(FieldPanel):
    def __init__(self, *args, **kwargs):
        kwargs['widget'] = ReadOnlyWidget
        super().__init__(*args, **kwargs)
