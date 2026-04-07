
# mapa de rotas da aplicação.

from django.urls import path
from .views import listar_tarefas, listar_tarefas_status, listar_tarefas_prioridade, listar_tarefas_id, listar_tarefas_filtro, listar_tarefas_atrasadas, listar_tarefas_titulo

urlpatterns =  [
    path('tarefas/', listar_tarefas),
    path('tarefas/status/<str:status>/', listar_tarefas_status),
    path('tarefas/prioridade/<str:prioridade>/', listar_tarefas_prioridade),
    path('tarefas/<int:id>/', listar_tarefas_id),
    path('tarefas/filtro/<str:status> <str:prioridade>/', listar_tarefas_filtro),
    path('tarefas/atrasadas/', listar_tarefas_atrasadas),
    path('tarefas/titulo/<str:titulo>/', listar_tarefas_titulo),
]
