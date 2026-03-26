
# mapa de rotas da aplicação.

from django.urls import path
from .views import listar_tarefas
from .views import listar_tarefas_status

urlpatterns =  [
    path('tarefas/', listar_tarefas),
    path('tarefas/ABERTA', listar_tarefas_status),
]
