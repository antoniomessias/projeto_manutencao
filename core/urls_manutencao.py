from django.urls import path
from .views import ManutencaoListView, ManutencaoCreateView

urlpatterns = [
    path('', ManutencaoListView.as_view(), name='manutencoes'),
    path('novo/', ManutencaoCreateView.as_view(), name='manutencoes_novo'),
]
