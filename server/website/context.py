# -*- coding: utf-8 -*-

from django.conf import settings
from django.utils import timezone
from django.utils.translation import get_language

from mahjong_portal.sections import MCR_SECTION, RIICHI_SECTION, section_home_url


def context(request):
    language = get_language()

    return {
        "SCHEME": settings.SCHEME,
        "SHORT_DATE_FORMAT": language == "ru" and "d.m.Y" or "Y-m-d",
        "CURRENT_YEAR": timezone.now().year,
        # Riichi / MCR site section of the page, None outside of sections (see mahjong_portal/sections.py)
        "GAME_SECTION": getattr(request, "game_section", None),
        "IS_MCR": getattr(request, "game_section", None) == MCR_SECTION,
        "RIICHI_HOME_URL": section_home_url(RIICHI_SECTION),
        "MCR_HOME_URL": section_home_url(MCR_SECTION),
    }
