from http import HTTPStatus

from django.conf import settings

from chord_metadata_service.mohpackets.models import Program, SystemicTherapy
from chord_metadata_service.mohpackets.permissible_values import (
    PRIMARY_SITE,
    TREATMENT_TYPE,
)
from chord_metadata_service.mohpackets.tests.endpoints.base import BaseTestCase

"""
    This module contains API tests related to discovery endpoints.

    It includes tests for:
    - /v3/discovery/programs/
    - /v3/discovery/sidebar_list/

"""


class DiscoveryTestCase(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.programs_url = "/v3/discovery/programs/"
        self.sidebar_list_url = "/v3/discovery/sidebar_list/"

    def test_discover_programs_authorized(self):
        """
        Verify /programs/ endpoint returns 200 OK and matches programs created with a valid token.
        """
        response = self.client.get(
            self.programs_url,
            HTTP_X_SERVICE_TOKEN=settings.QUERY_SERVICE_TOKEN,
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        programs = response.json()

        self.assertEqual(len(programs), Program.objects.count())

        db_program_ids = list(Program.objects.values_list("program_id", flat=True))
        for prog in programs:
            self.assertIn(prog["program_id"], db_program_ids)

    def test_discover_programs_unauthorized(self):
        """
        Verify /programs/ endpoint returns 401 Unauthorized with an invalid token.
        """
        response = self.client.get(
            self.programs_url,
            HTTP_X_SERVICE_TOKEN="invalid_token",
        )
        self.assertEqual(response.status_code, HTTPStatus.UNAUTHORIZED)

    def test_discover_sidebar_list_authorized(self):
        """
        Verify /sidebar_list/ endpoint returns 200 OK and valid contents with a valid token.
        """
        response = self.client.get(
            self.sidebar_list_url,
            HTTP_X_SERVICE_TOKEN=settings.QUERY_SERVICE_TOKEN,
        )
        self.assertEqual(response.status_code, HTTPStatus.OK)
        sidebar_list = response.json()

        self.assertIn("treatment_types", sidebar_list)
        self.assertIn("tumour_primary_sites", sidebar_list)
        self.assertIn("drug_names", sidebar_list)

        self.assertEqual(sidebar_list["treatment_types"], TREATMENT_TYPE)
        self.assertEqual(sidebar_list["tumour_primary_sites"], PRIMARY_SITE)

        db_drug_names = list(
            SystemicTherapy.objects.exclude(drug_name__isnull=True)
            .values_list("drug_name", flat=True)
            .order_by("drug_name")
            .distinct()
        )
        self.assertEqual(sidebar_list["drug_names"], db_drug_names)

    def test_discover_sidebar_list_unauthorized(self):
        """
        Verify /sidebar_list/ endpoint returns 401 Unauthorized with an invalid token.
        """
        response = self.client.get(
            self.sidebar_list_url,
            HTTP_X_SERVICE_TOKEN="invalid_token",
        )
        self.assertEqual(response.status_code, HTTPStatus.UNAUTHORIZED)
