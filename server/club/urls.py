# -*- coding: utf-8 -*-

from django.urls import re_path as url

from club.views import club_details, club_list, club_tournaments



def make_urlpatterns(segment="riichi/"):
    """segment: "riichi/" for the old URLs, "" inside a site section (/<lang>/mcr/clubs/)"""
    return [
        url(r"^" + segment + r"$", club_list, name="club_list"),
        url(r"^" + segment + r"(?P<slug>[\w\-]+)/$", club_details, name="club_details"),
        url(r"^" + segment + r"(?P<slug>[\w\-]+)/tournaments/$", club_tournaments, name="club_tournaments"),
    ]


urlpatterns = make_urlpatterns()
