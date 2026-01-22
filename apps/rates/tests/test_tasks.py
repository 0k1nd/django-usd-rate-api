import decimal
from unittest.mock import patch

from django.utils import timezone
import pytest

from apps.rates.models import RateRecord
from apps.rates.tasks import fetch_usd_rub_rate


@pytest.mark.django_db
@patch("apps.rates.tasks.requests.get")
def test_fetch_usd_rub_rate_success(mock_get):
    mock_get.return_value.status_code = 200
    mock_get.return_value.json.return_value = {
        "Valute": {
            "USD": {"Value": 90.1234}
        }
    }

    fetch_usd_rub_rate()

    record = RateRecord.objects.get()
    assert record.usd_rub == decimal.Decimal("90.1234")
    assert record.source == "cbr"
    assert record.is_cached is False
    assert record.api_requested_at <= timezone.now()


@pytest.mark.django_db
@patch("apps.rates.tasks.requests.get")
def test_fetch_usd_rub_rate_fallback_to_cache(mock_get):
    mock_get.side_effect = Exception("API error")

    cached = RateRecord.objects.create(
        usd_rub=decimal.Decimal("91.0000"),
        source="cbr",
        api_requested_at=timezone.now(),
        is_cached=False,
    )

    fetch_usd_rub_rate()

    assert RateRecord.objects.count() == 2
    latest = RateRecord.objects.order_by("-created_at").first()
    assert latest.usd_rub == cached.usd_rub
    assert latest.is_cached is True
