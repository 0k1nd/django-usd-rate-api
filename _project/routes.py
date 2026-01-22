from django.urls import path

from apps.rates.api.views import CurrentUsdRateView

urlpatterns = [
    path("get-current-usd/", CurrentUsdRateView.as_view(), name="get-current-usd"),
]
