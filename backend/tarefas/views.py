from django.utils import timezone

from django.http import JsonResponse
from .models import Tarefa, Usuario

# Create your views here.

# Aqui fica a lógica da aplicação. recebe uma requisição e retorna uma resposta.

def listar_tarefas(request):
    tarefas = Tarefa.objects.all().values()
    Tarefa.usuario_responsavel = str(Usuario.nome)
    return JsonResponse(list(tarefas), safe=False)


def listar_tarefas_status(request, status):
    status_validos = [choice[0] for choice in Tarefa.STATUS_CHOICES]
    
    if status not in status_validos:
        return JsonResponse({'erro': 'status inválido.'}, status=400)
    
    tarefas = Tarefa.objects.filter(status=status).values()
    return JsonResponse(list(tarefas), safe=False)

def listar_tarefas_prioridade(request,prioridade):
    prioridade_validos = [choice[0] for choice in Tarefa.PRIORIDADE_CHOICES]

    if prioridade not in prioridade_validos:
        return JsonResponse({'erro': 'prioridade inválida.'}, status=400)
    
    tarefas = Tarefa.objects.filter(prioridade=prioridade).values()
    return JsonResponse(list(tarefas), safe=False)

def listar_tarefas_id(request, id):
    tarefas = Tarefa.objects.filter(id=id).values()
    return JsonResponse(list(tarefas), safe=False)

def listar_tarefas_filtro(request, status, prioridade):
    status_validos = [choice[0] for choice in Tarefa.STATUS_CHOICES]
    prioridade_validos = [choice[0] for choice in Tarefa.PRIORIDADE_CHOICES]

    if status not in status_validos:
        return JsonResponse({'erro': 'status inválido.'}, status=400)
    
    if prioridade not in prioridade_validos:
        return JsonResponse({'erro': 'prioridade inválida.'}, status=400)
    
    tarefas = Tarefa.objects.filter(status=status, prioridade=prioridade).values()
    return JsonResponse(list(tarefas), safe=False)

def listar_tarefas_atrasadas(request):
    hoje = timezone.now().date()

    tarefas = Tarefa.objects.filter(data_entrega__lt=hoje).exclude(status='CONCLUIDA').values()

    return JsonResponse(list(tarefas), safe=False)

def listar_tarefas_titulo(request, titulo):
    tarefas = Tarefa.objects.filter(titulo__icontains=titulo).values()
    return JsonResponse(list(tarefas), safe=False)

