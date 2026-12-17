from wagtail import hooks

from .admin_views import ContactFormSubmissionViewSet


@hooks.register("register_admin_viewset")
def register_viewset():
    return ContactFormSubmissionViewSet()
