from django.utils.translation import gettext_lazy as _
from wagtail.admin.forms import WagtailAdminPageForm


class RecipePageForm(WagtailAdminPageForm):
    def clean(self):
        cleaned_data = super().clean()
        # Make sure if video_url is set, video_placeholder is also set
        video_url = cleaned_data.get('video_url')
        video_placeholder = cleaned_data.get('video_placeholder')
        if video_url and not video_placeholder:
            self.add_error('video_placeholder', _("Please select a placeholder image."))

        return cleaned_data
