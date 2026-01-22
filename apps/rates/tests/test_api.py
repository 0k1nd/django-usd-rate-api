from django.urls import reverse
import pytest
from rest_framework import status

from apps.rates.models import RateRecord


@pytest.mark.django_db
def test_get_current_usd_no_data(api_client):
    url = reverse("get-current-usd")
    response = api_client.get(url)

    assert response.status_code == status.HTTP_404_NOT_FOUND
    assert response.data["detail"] == "No rate data available yet"


@pytest.mark.django_db
def test_get_current_usd_with_data(api_client, rate_record_history):
    url = reverse("get-current-usd")
    response = api_client.get(url)

    assert response.status_code == status.HTTP_200_OK

    current = response.data["current_rate"]
    assert "usd_rub" in current
    assert "created_at" in current

    last_records = response.data["last_records"]
    assert len(last_records) == 10
    assert str(rate_record_history.id) != str(last_records[0]["id"]) if "id" in last_records[0] else True

    assert RateRecord.objects.count() == 11
