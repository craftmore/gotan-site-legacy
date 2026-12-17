from django.conf import settings
from django.conf.urls import include
from django.conf.urls.i18n import i18n_patterns
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import path
from django.views.generic import TemplateView
from formation import urls as formation_urls
from wagtail import urls as wagtail_urls
from wagtail.contrib.sitemaps.views import sitemap

from .views import healthcheck

urlpatterns = [
    path('formation/', include(formation_urls)),
    path('healthcheck/', healthcheck, name='healthcheck'),
    path('admin/', admin.site.urls),
    path('robots.txt', TemplateView.as_view(template_name='robots.txt', content_type='text/plain')),
    path('', include('gotan.apps.recipes.urls')),
]

if settings.DEBUG:
    from django.views import defaults  # noqa isort:skip

    urlpatterns.extend(
        [
            path('400', defaults.bad_request, {'exception': ""}),
            path('403', defaults.permission_denied, {'exception': ""}),
            path('404', defaults.page_not_found, {'exception': ""}),
            path('500', defaults.server_error),
            path('csrf', TemplateView.as_view(template_name='403_csrf.html')),
        ]
        + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    )

    # Try to load the django-debug-toolbar if it's available.
    try:
        import debug_toolbar  # noqa isort:skip
    except ImportError:
        pass
    else:
        urlpatterns.append(path('__debug__/', include(debug_toolbar.urls)))
urlpatterns += [
    path('cms/', include('wagtail.admin.urls')),
    path('sitemap.xml', sitemap),
    path('documents/', include('wagtail.documents.urls')),
]

urlpatterns += i18n_patterns(
    path('', include(wagtail_urls)),
)
