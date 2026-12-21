from rest_framework import viewsets
from rest_framework.permissions import IsAuthenticated
from .models import Consulta, Profissional
from .serializers import ConsultaSerializer, ProfissionalSerializer


class ProfissionalViewSet(viewsets.ModelViewSet):
    queryset = Profissional.objects.all().order_by("id")
    serializer_class = ProfissionalSerializer
    permission_classes = [IsAuthenticated]


class ConsultaViewSet(viewsets.ModelViewSet):
    serializer_class = ConsultaSerializer
    permission_classes = [IsAuthenticated]

    def get_queryset(self):
        queryset = Consulta.objects.select_related("profissional").all().order_by("data")
        profissional_id = self.request.query_params.get("profissional_id")
        if profissional_id:
            queryset = queryset.filter(profissional_id=profissional_id)
        return queryset