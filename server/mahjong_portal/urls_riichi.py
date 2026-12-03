# -*- coding: utf-8 -*-
# urlconf of the Riichi section: /<lang>/riichi/... (see mahjong_portal/sections.py)

from django.conf.urls import include
from django.conf.urls.i18n import i18n_patterns
from django.urls import re_path as url

from mahjong_portal.urls import base_urlpatterns, section_public_patterns

urlpatterns = base_urlpatterns + i18n_patterns(url(r"^riichi/", include(section_public_patterns())))
