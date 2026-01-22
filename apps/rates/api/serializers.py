from rest_framework import serializers

from apps.rates.models import RateRecord


class RateRecordSerializer(serializers.ModelSerializer):
    class Meta:
        model = RateRecord
        fields = (
            "usd_rub",
            "source",
            "api_requested_at",
            "is_cached",
            "created_at",
        )