
from rest_framework import generics
from rest_framework.response import Response
from rest_framework import status

from .models import Guide, HistoryEntry
from .serializers import GuideSerializer


class GuideListCreateView(generics.ListCreateAPIView):
    queryset = Guide.objects.all().order_by('-id')
    serializer_class = GuideSerializer

    def perform_create(self, serializer):
        guide = serializer.save(estado=1)

        # Registrar el estatus inicial en el historial
        HistoryEntry.objects.create(
            guia=guide,
            estado=1
        )


class GuideDetailView(generics.RetrieveAPIView):
    queryset = Guide.objects.all()
    serializer_class = GuideSerializer


class GuideStatusUpdateView(generics.UpdateAPIView):
    queryset = Guide.objects.all()
    serializer_class = GuideSerializer
    http_method_names = ['patch', 'options']

    transiciones_permitidas = {
        0: [],
        1: [0, 2],
        2: [0, 3],
        3: [],
    }

    def update(self, request, *args, **kwargs):
        guide = self.get_object()
        nuevo_estado = request.data.get('estado')

        if nuevo_estado is None:
            return Response(
                {'error': 'Debes proporcionar un nuevo estatus.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        try:
            nuevo_estado = int(nuevo_estado)
        except (ValueError, TypeError):
            return Response(
                {'error': 'El estatus debe ser un número válido.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if nuevo_estado not in dict(Guide.ESTADOS):
            return Response(
                {'error': 'El estatus proporcionado no existe.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        if nuevo_estado not in self.transiciones_permitidas[guide.estado]:
            return Response(
                {'error': 'La transición de estatus no está permitida.'},
                status=status.HTTP_400_BAD_REQUEST
            )

        guide.estado = nuevo_estado
        guide.save(update_fields=['estado'])

        HistoryEntry.objects.create(
            guia=guide,
            estado=nuevo_estado
        )

        return Response(
            GuideSerializer(guide).data,
            status=status.HTTP_200_OK
        )

