# -*- coding: utf-8 -*-

from django.urls import re_path as url

from tournament.views import (
    pantheon_tournament_registration,
    tournament_announcement,
    tournament_application,
    tournament_details,
    tournament_list,
    tournament_registration,
)



def make_urlpatterns(segment="riichi/"):
    """segment: "riichi/" for the old URLs, "" inside a site section (/<lang>/mcr/tournaments/2026/)"""
    return [
        url(r"^new/$", tournament_application, name="tournament_application"),
        url(r"^" + segment + r"(?P<year>\d+)/$", tournament_list, name="tournament_list"),
        url(r"^registration/(?P<tournament_id>\d+)/$", tournament_registration, name="tournament_registration"),
        url(
            r"^registration/(?P<tournament_id>\d+)/pantheon/$",
            pantheon_tournament_registration,
            name="pantheon_tournament_registration",
        ),
        # after "registration/<id>/": without a segment it would match "<type>/<year>/" too
        url(r"^" + segment + r"(?P<tournament_type>[\w\-]+)/(?P<year>\d+)/$", tournament_list, name="tournament_ema_list"),
        url(r"^" + segment + r"(?P<slug>[\w\-]+)/$", tournament_details, name="tournament_details"),
        url(r"^" + segment + r"(?P<slug>[\w\-]+)/announcement/$", tournament_announcement, name="tournament_announcement"),
    ]


urlpatterns = make_urlpatterns()
