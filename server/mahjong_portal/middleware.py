# -*- coding: utf-8 -*-

from urllib.parse import urlsplit

from mahjong_portal.sections import SECTION_GAME_TYPES, SECTION_URLCONFS, RIICHI_SECTION, section_from_path


class GameSectionMiddleware:
    """Pick the Riichi or MCR section from the URL (see mahjong_portal/sections.py).

    Must run before LocaleMiddleware: it looks for language-prefixed patterns in request.urlconf.
    """

    def __init__(self, get_response):
        self.get_response = get_response

    def __call__(self, request):
        section = section_from_path(request.path_info)

        # the language switcher posts to /i18n/setlang/ with the page to return to in "next":
        # resolve that page with its section's urlconf, or the language would not change in it
        if section is None and request.path_info.startswith("/i18n/"):
            next_url = request.POST.get("next") or request.GET.get("next") or request.META.get("HTTP_REFERER", "")
            section = section_from_path(urlsplit(next_url).path)
            request.urlconf = SECTION_URLCONFS[section] if section else None
            section = None
        elif section is not None:
            request.urlconf = SECTION_URLCONFS[section]

        request.game_section = section
        request.game_type = SECTION_GAME_TYPES[section or RIICHI_SECTION]
        return self.get_response(request)
