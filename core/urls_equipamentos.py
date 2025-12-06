from django.urls import path
from .views import (
    EquipamentoListView, EquipamentoDetailView,
    EquipamentoCreateView, EquipamentoUpdateView,
    EquipamentoDeleteView
)

urlpatterns = [
    path('', EquipamentoListView.as_view(), name='equipamentos'),
    path('novo/', EquipamentoCreateView.as_view(), name='equipamento_novo'),
    path('<int:pk>/', EquipamentoDetailView.as_view(), name='equipamento_detalhe'),
    path('editar/<int:pk>/', EquipamentoUpdateView.as_view(), name='equipamento_editar'),
    path('deletar/<int:pk>/', EquipamentoDeleteView.as_view(), name='equipamento_deletar'),
]
