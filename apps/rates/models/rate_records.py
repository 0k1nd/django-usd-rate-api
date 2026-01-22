from django.db import models


class RateRecord(models.Model):
    usd_rub = models.DecimalField(
        max_digits=10,
        decimal_places=4,
        verbose_name="курс USD/RUB"
    )
    source = models.CharField(
        max_length=16,
        default="cbr",
        verbose_name="источник"
    )
    api_requested_at = models.DateTimeField(
        verbose_name="время запроса к API"
    )
    is_cached = models.BooleanField(
        default=False,
        verbose_name="получено из кэша"
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="запись от"
    )

    class Meta:
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["-created_at"]),
        ]

    def __str__(self):
        return f"{self.usd_rub} ({self.created_at:%Y-%m-%d %H:%M:%S})"
    