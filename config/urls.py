from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),

    path('', include('core.urls')),

    path('equipamentos/', include('core.urls_equipamentos')),
    path('manutencoes/', include('core.urls_manutencao')),
]


