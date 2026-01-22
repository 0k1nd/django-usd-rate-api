# apps/rates/tasks.py
import decimal

from celery import shared_task
from django.utils import timezone
import requests

from apps.rates.constants import CBR_JSON_URL
from apps.rates.models import RateRecord


@shared_task
def fetch_usd_rub_rate():
    use_cache = False
    value: decimal.Decimal | None = None

    try:
        response = requests.get(CBR_JSON_URL, timeout=10)
        if 200 <= response.status_code < 300:
            data = response.json()
            usd_info = data["Valute"]["USD"]
            value = decimal.Decimal(str(usd_info["Value"]))
        else:
            use_cache = True
    except Exception:
        use_cache = True

    if use_cache:
        last_record = RateRecord.objects.first()
        if last_record is None:
            raise RuntimeError(
                "Cannot fetch USD/RUB rate and no cached records available"
            )
        value = last_record.usd_rub

    RateRecord.objects.create(
        usd_rub=value,
        source="cbr",
        api_requested_at=timezone.now(),
        is_cached=use_cache,
    )
