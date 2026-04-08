import json
from http import HTTPStatus
from unittest.mock import patch

from django.forms.models import model_to_dict

from chord_metadata_service.mohpackets.tests.endpoints.base import BaseTestCase
from chord_metadata_service.mohpackets.tests.factories import (
    BiomarkerFactory,
    ComorbidityFactory,
    ExposureFactory,
    RadiationFactory,
    SurgeryFactory,
)


class IngestionAPITestCase(BaseTestCase):
    def setUp(self):
        super().setUp()
        self.biomarkers_url = "/v3/ingest/biomarkers/"
        self.comorbidities_url = "/v3/ingest/comorbidities/"
        self.exposures_url = "/v3/ingest/exposures/"
        self.radiations_url = "/v3/ingest/radiations/"
        self.surgeries_url = "/v3/ingest/surgeries/"

    def test_create_instances_handles_exception(self):
        """
        Test that an exception during object creation results in a 400 BAD_REQUEST.
        This tests the general exception handler inside create_instances.
        """
        biomarker = BiomarkerFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(biomarker)

        # We patch the save method or create method to raise an Exception
        with patch('chord_metadata_service.mohpackets.models.Biomarker.objects.create') as mock_create:
            mock_create.side_effect = Exception("Database error simulation")

            response = self.client.post(
                self.biomarkers_url,
                data=json.dumps([data_dict]),
                content_type="application/json",
                HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
            )

            self.assertEqual(response.status_code, HTTPStatus.BAD_REQUEST)
            self.assertIn("error", response.json())
            self.assertEqual(response.json()["error"], "Database error simulation")

    def test_ingest_biomarker_authorized(self):
        biomarker = BiomarkerFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(biomarker)
        response = self.client.post(
            self.biomarkers_url,
            data=json.dumps([data_dict]),
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_ingest_comorbidity_authorized(self):
        comorbidity = ComorbidityFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(comorbidity)
        response = self.client.post(
            self.comorbidities_url,
            data=json.dumps([data_dict]),
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_ingest_exposure_authorized(self):
        exposure = ExposureFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(exposure)
        response = self.client.post(
            self.exposures_url,
            data=json.dumps([data_dict]),
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_ingest_radiation_authorized(self):
        radiation = RadiationFactory.build(treatment_uuid=self.treatments[0])
        data_dict = model_to_dict(radiation)
        response = self.client.post(
            self.radiations_url,
            data=json.dumps([data_dict]),
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_ingest_surgery_authorized(self):
        surgery = SurgeryFactory.build(treatment_uuid=self.treatments[0])
        data_dict = model_to_dict(surgery)
        response = self.client.post(
            self.surgeries_url,
            data=json.dumps([data_dict]),
            content_type="application/json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )
        self.assertEqual(response.status_code, HTTPStatus.CREATED)
