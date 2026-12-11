
from django.urls import path

from .views import (
    GuideListCreateView,
    GuideDetailView,
    GuideStatusUpdateView,
)

urlpatterns = [
    path('guides/', GuideListCreateView.as_view(), name='guide-list-create'),
    path('guides/<int:pk>/', GuideDetailView.as_view(), name='guide-detail'),
    path(
        'guides/<int:pk>/status/',
        GuideStatusUpdateView.as_view(),
        name='guide-status-update'
    ),
]
