from rest_framework import status
from rest_framework.generics import GenericAPIView
from rest_framework.response import Response

from apps.rates.api.serializers import RateRecordSerializer
from apps.rates.models import RateRecord


class CurrentUsdRateView(GenericAPIView):
    serializer_class = RateRecordSerializer

    def get(self, request, *args, **kwargs):
        queryset = RateRecord.objects.all()

        current = queryset.first()
        if not current:
            return Response(
                {"detail": "No rate data available yet"},
                status=status.HTTP_404_NOT_FOUND,
            )
        
        history_qs = queryset[1:11]

        current_data = self.get_serializer(current).data
        history_data = self.get_serializer(history_qs, many=True).data

        return Response(
            {
                "current_rate": current_data,
                "last_records": history_data,
            }
        )
