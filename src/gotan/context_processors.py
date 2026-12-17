from wagtail.models import Locale

from gotan.apps.cms.models import AbstractBasePage


def get_header_pages(request):
    try:
        locale = Locale.objects.get(language_code=request.LANGUAGE_CODE)
    except Locale.DoesNotExist:
        locale = Locale.objects.first()

    return {'header_pages': AbstractBasePage.get_header_pages_for_locale(locale)}
