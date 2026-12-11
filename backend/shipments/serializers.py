
from rest_framework import serializers
from .models import Guide, HistoryEntry


class HistoryEntrySerializer(serializers.ModelSerializer):
    estado_nombre = serializers.CharField(
        source='get_estado_display',
        read_only=True
    )

    class Meta:
        model = HistoryEntry
        fields = ['id', 'fecha', 'estado', 'estado_nombre']


class GuideSerializer(serializers.ModelSerializer):
    historial = HistoryEntrySerializer(many=True, read_only=True)

    class Meta:
        model = Guide
        fields = [
            'id',
            'guia',
            'origen',
            'destino',
            'destinatario',
            'fecha',
            'estado',
            'historial',
        ]
