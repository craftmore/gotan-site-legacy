from django.utils.translation import gettext_lazy as _

TEXT_BLOCK_LAYOUT = [("one_column", _("One column")), ("two_column", _("Two column"))]
TEXT_BLOCK_LAYOUT_DEFAULT = TEXT_BLOCK_LAYOUT[0][0]

BLOCK_LAYOUT = [("left", _("Left oriented")), ("right", _("Right oriented"))]
BLOCK_LAYOUT_DEFAULT = BLOCK_LAYOUT[0][0]


THEME = [("purple", _("Purple")), ("white", _("White"))]

THEME_DEFAULT = THEME[0][0]
