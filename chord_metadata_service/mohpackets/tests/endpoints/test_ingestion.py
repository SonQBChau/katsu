from http import HTTPStatus
from unittest.mock import patch

from django.forms.models import model_to_dict

from chord_metadata_service.mohpackets.tests.endpoints.base import BaseTestCase
from chord_metadata_service.mohpackets.tests.factories import (
    BiomarkerFactory,
    ComorbidityFactory,
    ExposureFactory,
    FollowUpFactory,
    RadiationFactory,
    SurgeryFactory,
)


class IngestionTestCase(BaseTestCase):
    def setUp(self):
        super().setUp()

    def test_create_instances_success(self):
        """
        Test the successful creation of instances using create_instances via Biomarker API.
        """
        biomarker = BiomarkerFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(biomarker)

        response = self.client.post(
            "/v3/ingest/biomarkers/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(
            response.status_code,
            HTTPStatus.CREATED,
            f"Expected {HTTPStatus.CREATED}, got {response.status_code}. Content: {response.content}"
        )
        self.assertIn("created", response.json())

    @patch("chord_metadata_service.mohpackets.models.Biomarker.objects.create")
    def test_create_instances_exception(self, mock_create):
        """
        Test that create_instances catches exceptions and returns a 400 Bad Request.
        """
        mock_create.side_effect = Exception("Database error")

        biomarker = BiomarkerFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(biomarker)

        response = self.client.post(
            "/v3/ingest/biomarkers/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(
            response.status_code,
            HTTPStatus.BAD_REQUEST,
            f"Expected {HTTPStatus.BAD_REQUEST}, got {response.status_code}."
        )
        self.assertIn("error", response.json())
        self.assertEqual(response.json()["error"], "Database error")

    def test_biomarker_ingestion_endpoint(self):
        """Test Biomarker ingestion endpoint."""
        biomarker = BiomarkerFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(biomarker)

        response = self.client.post(
            "/v3/ingest/biomarkers/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_comorbidity_ingestion_endpoint(self):
        """Test Comorbidity ingestion endpoint."""
        comorbidity = ComorbidityFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(comorbidity)

        response = self.client.post(
            "/v3/ingest/comorbidities/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_exposure_ingestion_endpoint(self):
        """Test Exposure ingestion endpoint."""
        exposure = ExposureFactory.build(donor_uuid=self.donors[0])
        data_dict = model_to_dict(exposure)

        response = self.client.post(
            "/v3/ingest/exposures/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_followup_ingestion_endpoint(self):
        """Test FollowUp ingestion endpoint."""
        followup = FollowUpFactory.build(treatment_uuid=self.treatments[0])
        data_dict = model_to_dict(followup)

        response = self.client.post(
            "/v3/ingest/followups/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_radiation_ingestion_endpoint(self):
        """Test Radiation ingestion endpoint."""
        radiation = RadiationFactory.build(treatment_uuid=self.treatments[0])
        data_dict = model_to_dict(radiation)

        response = self.client.post(
            "/v3/ingest/radiations/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)

    def test_surgery_ingestion_endpoint(self):
        """Test Surgery ingestion endpoint."""
        surgery = SurgeryFactory.build(treatment_uuid=self.treatments[0])
        data_dict = model_to_dict(surgery)

        response = self.client.post(
            "/v3/ingest/surgeries/",
            data=[data_dict],
            content_type="application/json",
            format="json",
            HTTP_AUTHORIZATION=f"Bearer {self.user_2.token}",
        )

        self.assertEqual(response.status_code, HTTPStatus.CREATED)
