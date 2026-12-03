# -*- coding: utf-8 -*-

from django.conf import settings as django_settings
from django.utils import timezone

from player.models import Player
from rating.models import RatingDelta
from settings.models import Country
from tournament.models import Tournament, TournamentResult
from utils.general import make_random_letters_and_digit_string


class RatingTestMixin(object):
    country = None
    player = None

    def set_up_initial_objects(self):
        self.country = Country.objects.create(
            code=django_settings.PORTAL_COUNTRY_CODE, code2="PT", iso=620, name="Portugal"
        )
        self.player = self.create_player()

    def create_tournament(self, players=1, sessions=1, start_date=None, end_date=None, tournament_type=Tournament.EMA):
        start_date = start_date or timezone.now().date()
        end_date = end_date or timezone.now().date()
        return Tournament.objects.create(
            name="test",
            slug=make_random_letters_and_digit_string(),
            start_date=start_date,
            end_date=end_date,
            country=self.country,
            tournament_type=tournament_type,
            number_of_players=players,
            number_of_sessions=sessions,
        )

    def create_player(self, country_code=None):
        if country_code:
            # code2 and iso are required; code2 is unique, so reuse the test code
            country, _ = Country.objects.get_or_create(
                code=country_code, defaults={"name": country_code, "code2": country_code, "iso": 0}
            )
        else:
            country = self.country

        # Player.slug is computed from the name, and (first_name, last_name) is unique
        return Player.objects.create(
            first_name="test", last_name=make_random_letters_and_digit_string(), country=country
        )

    def create_tournament_result(self, tournament, place, player=None):
        player = player or self.player
        return TournamentResult.objects.create(place=place, tournament=tournament, player=player)

    def create_rating_delta(self, rating, tournament, player, delta, rating_date):
        return RatingDelta.objects.create(
            tournament=tournament,
            tournament_place=1,
            rating=rating,
            player=player,
            delta=delta,
            base_rank=0,
            date=rating_date,
        )
