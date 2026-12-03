# -*- coding: utf-8 -*-
"""
The public site has two sections that look like separate sites: Riichi and MCR.

URLs are /<lang>/riichi/... and /<lang>/mcr/... . GameSectionMiddleware reads the section
from the path and serves the request with that section's urlconf (urls_riichi / urls_mcr),
so every {% url %} on the page stays inside the section. Views read request.game_type
to show only tournaments and ratings of that game.

Paths without a section (old links /en/tournaments/riichi/..., admin, API) use the root
urlconf and count as Riichi; the root home page /<lang>/ is the section chooser.
"""

from django.conf import settings
from django.urls import reverse

RIICHI_SECTION = "riichi"
MCR_SECTION = "mcr"

# section slug -> Tournament.game_type (Tournament.RIICHI = 0, Tournament.MCR = 1)
SECTION_GAME_TYPES = {RIICHI_SECTION: 0, MCR_SECTION: 1}

SECTION_URLCONFS = {
    RIICHI_SECTION: "mahjong_portal.urls_riichi",
    MCR_SECTION: "mahjong_portal.urls_mcr",
}

LANGUAGE_CODES = {code for code, _ in settings.LANGUAGES}


def section_from_path(path):
    """'/en/mcr/players/5/' -> 'mcr', '/mcr/' -> 'mcr', '/en/players/5/' -> None"""
    parts = [part for part in path.split("/") if part]
    if parts and parts[0] in LANGUAGE_CODES:
        parts = parts[1:]
    if parts and parts[0] in SECTION_GAME_TYPES:
        return parts[0]
    return None


def get_game_type(request):
    """Game type of the current section; Riichi outside of sections."""
    return getattr(request, "game_type", SECTION_GAME_TYPES[RIICHI_SECTION])


def section_home_url(section):
    return reverse("home", urlconf=SECTION_URLCONFS[section])
