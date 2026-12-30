
from django.contrib.auth.hashers import make_password
from rest_framework import serializers
from .models import Guia, Estatus, Usuario


class EstatusSerializer(serializers.ModelSerializer):

    class Meta:
        model = Estatus
        fields = [
            'id',
            'status',
            'timestamp',
            'updatedBy',
        ]


class GuiaSerializer(serializers.ModelSerializer):

    historial = EstatusSerializer(many=True, read_only=True)
    currentStatus = serializers.CharField(required=False)

    class Meta:
        model = Guia
        fields = [
            'id',
            'trackingNumber',
            'origin',
            'destination',
            'createdAt',
            'updatedAt',
            'currentStatus',
            'historial',
        ]
        read_only_fields = ['id', 'createdAt', 'updatedAt']


class UsuarioSerializer(serializers.ModelSerializer):

    class Meta:
        model = Usuario
        fields = [
            'id',
            'name',
            'email',
            'password',
            'createdAt',
            'updatedAt',
        ]
        read_only_fields = ['id', 'createdAt', 'updatedAt']
        extra_kwargs = {
            'password': {'write_only': True}
        }

    def create(self, validated_data):
        # Aplicar hashing antes de guardar la contraseña
        validated_data['password'] = make_password(
            validated_data['password']
        )
        return super().create(validated_data)

    def update(self, instance, validated_data):
        # Aplicar hashing únicamente si se proporciona una contraseña nueva
        password = validated_data.pop('password', None)

        if password:
            instance.password = make_password(password)

        return super().update(instance, validated_data)

    def validate_password(self, value):
        if not value:
            raise serializers.ValidationError(
                "La contraseña es obligatoria."
            )
        return value

