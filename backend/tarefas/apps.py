from django.apps import AppConfig

# define a configuração do app dentro do Django.

class TarefasConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'tarefas'
