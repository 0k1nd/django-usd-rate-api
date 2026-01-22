import decimal

from django.utils import timezone
import pytest
from rest_framework.test import APIClient

from apps.rates.models import RateRecord


@pytest.fixture
def api_client():
    return APIClient()


@pytest.fixture
def rate_record():
    return RateRecord.objects.create(
        usd_rub=decimal.Decimal("90.1234"),
        source="cbr",
        api_requested_at=timezone.now(),
        is_cached=False,
    )


@pytest.fixture
def rate_record_history():
    from datetime import timedelta

    now = timezone.now()

    current = RateRecord.objects.create(
        usd_rub=decimal.Decimal("90.1234"),
        source="cbr",
        api_requested_at=now,
        is_cached=False,
    )

    for i in range(1, 11):
        RateRecord.objects.create(
            usd_rub=decimal.Decimal(f"{90 + i/10000:.4f}"),
            source="cbr",
            api_requested_at=now - timedelta(minutes=i),
            is_cached=False,
        )

    return current
