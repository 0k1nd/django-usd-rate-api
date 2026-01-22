from django.contrib import admin

from apps.rates.models import RateRecord


@admin.register(RateRecord)
class RateRecordAdmin(admin.ModelAdmin):
    list_display = (
        "created_at",
        "usd_rub",
        "source",
        "api_requested_at"
    )
    readonly_fields = (
        "usd_rub",
        "source",
        "api_requested_at",
        "is_cached",
        "created_at",
    )
