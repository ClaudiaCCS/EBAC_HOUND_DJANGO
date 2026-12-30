
from django.urls import path
from .views import GuiaViewSet


urlpatterns = [

    # Crear guía
    path(
        'crear-guia/',
        GuiaViewSet.as_view({'post': 'create'}),
        name='crear-guia'
    ),

    # Actualizar guía
    path(
        'actualizar-guia/<int:pk>/',
        GuiaViewSet.as_view({
            'put': 'update',
            'patch': 'partial_update'
        }),
        name='actualizar-guia'
    ),

    # Obtener guía
    path(
        'obtener-guia/<int:pk>/',
        GuiaViewSet.as_view({'get': 'retrieve'}),
        name='obtener-guia'
    ),

    # Eliminar guía
    path(
        'eliminar-guia/<int:pk>/',
        GuiaViewSet.as_view({'delete': 'destroy'}),
        name='eliminar-guia'
    ),
]

