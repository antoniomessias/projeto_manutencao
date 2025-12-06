from django.urls import path, include
from .views import EquipamentoCreateView, EquipamentoDeleteView, EquipamentoDetailView, EquipamentoListView, EquipamentoUpdateView, login_view, logout_view, home

urlpatterns = [
    path('login/', login_view, name='login'),
    path('logout/', logout_view, name='logout'),
    path('', home, name='home'),
    path('registro/', include('core.urls_register')),
    path('equipamentos/', EquipamentoListView.as_view(), name='equipamentos'),
    path('equipamentos/novo/', EquipamentoCreateView.as_view(), name='equipamento_novo'),
    path('equipamentos/<int:pk>/', EquipamentoDetailView.as_view(), name='equipamento_detalhe'),
    path('equipamentos/<int:pk>/editar/', EquipamentoUpdateView.as_view(), name='equipamento_editar'),
    path('equipamentos/<int:pk>/deletar/', EquipamentoDeleteView.as_view(), name='equipamento_deletar'),

]
