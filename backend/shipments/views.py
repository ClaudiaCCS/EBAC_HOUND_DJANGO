
from django.db import transaction
from django.shortcuts import get_object_or_404

from rest_framework import viewsets, status
from rest_framework.response import Response

from .models import Guia, Estatus
from .serializers import GuiaSerializer



# Transiciones permitidas entre estados
TRANSICIONES_PERMITIDAS = {
    "Pendiente": ["Cancelada", "En tránsito"],
    "En tránsito": ["Cancelada", "Entregada"],
    "Cancelada": [],
    "Entregada": [],
}


class GuiaViewSet(viewsets.ModelViewSet):

    queryset = Guia.objects.all().order_by('-id')
    serializer_class = GuiaSerializer

    # Crear una guía y registrar su estado inicial
    @transaction.atomic
    def perform_create(self, serializer):

        guide = serializer.save(currentStatus="Pendiente")

        Estatus.objects.create(
            guideId=guide,
            status="Pendiente",
            updatedBy="Sistema"
        )

    # Actualizar una guía
    def update(self, request, *args, **kwargs):

        partial = kwargs.pop('partial', False)

        with transaction.atomic():

            # Obtener y bloquear la guía durante la actualización
            guide = get_object_or_404(
                self.get_queryset().select_for_update(),
                pk=kwargs.get('pk')
            )

            serializer = self.get_serializer(
                guide,
                data=request.data,
                partial=partial
            )

            serializer.is_valid(raise_exception=True)

            nuevo_estado = serializer.validated_data.get(
                'currentStatus'
            )

            # Validar únicamente cuando se solicita cambiar el estado
            if nuevo_estado is not None and nuevo_estado != guide.currentStatus:

                if nuevo_estado not in TRANSICIONES_PERMITIDAS:
                    return Response(
                        {'error': 'El estatus proporcionado no existe.'},
                        status=status.HTTP_400_BAD_REQUEST
                    )

                estados_permitidos = TRANSICIONES_PERMITIDAS[
                    guide.currentStatus
                ]

                if nuevo_estado not in estados_permitidos:
                    return Response(
                        {
                            'error':
                            'La transición de estatus no está permitida.'
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                updated_by = request.data.get('updatedBy') or 'Sistema'

                if not isinstance(updated_by, str) or len(updated_by) > 20:
                    return Response(
                        {
                            'error':
                            'El campo updatedBy no puede superar 20 caracteres.'
                        },
                        status=status.HTTP_400_BAD_REQUEST
                    )

                # Guardar la guía y su historial en una sola transacción
                guide = serializer.save()

                Estatus.objects.create(
                    guideId=guide,
                    status=nuevo_estado,
                    updatedBy=updated_by
                )

            else:
                # Actualizar otros datos sin modificar el historial
                guide = serializer.save()

        return Response(
            GuiaSerializer(guide).data,
            status=status.HTTP_200_OK
        )
