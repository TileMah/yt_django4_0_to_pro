# -*- coding: utf-8 -*-

from django.conf.urls import include
from django.conf.urls.i18n import i18n_patterns
from django.contrib import admin
from django.contrib.sitemaps.views import sitemap
from django.urls import re_path as url
from django.views.decorators.cache import cache_page

from mahjong_portal.sitemap import (
    ClubSitemap,
    EMATournamentListSitemap,
    PlayerSitemap,
    RatingSitemap,
    StaticSitemap,
    TournamentAnnouncementSitemap,
    TournamentListSitemap,
    TournamentSitemap,
)
from online.views import (
    add_game_log,
    add_penalty_game,
    admin_confirm_player,
    check_new_notifications,
    close_registration,
    confirm_player,
    create_start_game_notification,
    finish_game_api,
    game_finish,
    get_allowed_players,
    get_tournament_status,
    open_registration,
    prepare_next_round,
    process_notification,
    send_team_names_to_pantheon,
)
from website.views import finished_tournaments_api, players_api, update_info_from_pantheon_api

sitemaps = {
    "static": StaticSitemap,
    "tournament_list": TournamentListSitemap,
    "ema_tournaments_list": EMATournamentListSitemap,
    "tournament_details": TournamentSitemap,
    "tournament_announcement_details": TournamentAnnouncementSitemap,
    "club_details": ClubSitemap,
    "player_details": PlayerSitemap,
    "rating_details": RatingSitemap,
}

urlpatterns = [
    url(r"^admin/", include(admin.site.urls[:2])),
    url(r"^i18n/", include("django.conf.urls.i18n")),
    url(
        r"^sitemap\.xml$",
        cache_page(86400)(sitemap),
        {"sitemaps": sitemaps},
        name="django.contrib.sitemaps.views.sitemap",
    ),
    url("^api/v0/players/$", players_api),
    url("^api/v0/tournaments/finished/$", finished_tournaments_api),
    url("^api/v0/update_info_from_pantheon/$", update_info_from_pantheon_api),
    url("^api/v0/finish_game_api/$", finish_game_api),
    url("^api/v0/autobot/open_registration$", open_registration),
    url("^api/v0/autobot/close_registration$", close_registration),
    url("^api/v0/autobot/check_notifications$", check_new_notifications),
    url("^api/v0/autobot/process_notification$", process_notification),
    url("^api/v0/autobot/prepare_next_round$", prepare_next_round),
    url("^api/v0/autobot/confirm_player$", confirm_player),
    url("^api/v0/autobot/admin_confirm_player$", admin_confirm_player),
    url("^api/v0/autobot/create_start_game_notification$", create_start_game_notification),
    url("^api/v0/autobot/game_finish$", game_finish),
    url("^api/v0/autobot/add_game_log$", add_game_log),
    url("^api/v0/autobot/get_tournament_status$", get_tournament_status),
    url("^api/v0/autobot/get_tournament_players$", get_allowed_players),
    url("^api/v0/autobot/add_penalty_game$", add_penalty_game),
    url("^api/v0/autobot/send_team_names_to_pantheon$", send_team_names_to_pantheon),
    url(r"^online/", include("online.urls")),
    url("i18n/", include("django.conf.urls.i18n")),
]

# admin, API and other pages that are the same for both sections
base_urlpatterns = list(urlpatterns)


def section_public_patterns():
    """Public pages of one section (/<lang>/riichi/... or /<lang>/mcr/...), see mahjong_portal/sections.py.
    Inside a section, tournament and rating URLs have no extra "riichi/" segment."""
    from club.urls import make_urlpatterns as club_urlpatterns
    from rating.urls import make_urlpatterns as rating_urlpatterns
    from tournament.urls import make_urlpatterns as tournament_urlpatterns

    return [
        url(r"", include("website.urls")),
        url(r"^rating/", include(rating_urlpatterns(""))),
        url(r"^tournaments/", include(tournament_urlpatterns(""))),
        url(r"^clubs/", include(club_urlpatterns(""))),
        url(r"^players/", include("player.urls")),
        url(r"^tenhou/", include("player.tenhou.urls")),
        url(r"^ms/", include("player.mahjong_soul.urls")),
        url(r"^system/", include("system.urls")),
        url(r"^ema/", include("ema.urls")),
        url(r"^account/", include("account.urls")),
        url(r"^wiki/", include("wiki.urls")),
        url(r"^league/", include("league.urls")),
        url(r"^titles/", include("title.urls")),
    ]


# pages without a section: old links (/en/tournaments/riichi/...) keep working as Riichi,
# and /<lang>/ is the section chooser
urlpatterns += i18n_patterns(
    url(r"", include("website.urls")),
    url(r"^rating/", include("rating.urls")),
    url(r"^tournaments/", include("tournament.urls")),
    url(r"^clubs/", include("club.urls")),
    url(r"^players/", include("player.urls")),
    url(r"^tenhou/", include("player.tenhou.urls")),
    url(r"^ms/", include("player.mahjong_soul.urls")),
    url(r"^system/", include("system.urls")),
    url(r"^ema/", include("ema.urls")),
    url(r"^account/", include("account.urls")),
    url(r"^wiki/", include("wiki.urls")),
    url(r"^league/", include("league.urls")),
    url(r"^titles/", include("title.urls")),
    url("i18n/", include("django.conf.urls.i18n")),
)
