from django.http import JsonResponse
from .models import Usuario

# Create your views here.

def listar_usuarios(request):
    usuarios = Usuario.objects.all().values()
    return JsonResponse(list(usuarios), safe=False)

def listar_usuario_id(request, id):
    usuarios = Usuario.objects.filter(id=id).values()
    return JsonResponse(list(usuarios), safe=False)



