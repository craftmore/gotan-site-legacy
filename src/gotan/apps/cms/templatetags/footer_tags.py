from django.template import Library

from gotan.apps.cms.models import FooterMenu

register = Library()


@register.inclusion_tag('gotan/cms/templatetags/footer.html', takes_context=True)
def render_footer(context):
    context = context.flatten()
    try:
        page = context['page']
        context['footer'] = FooterMenu.objects.get(locale=page.locale)
    except (KeyError, FooterMenu.DoesNotExist):
        pass
    return context
