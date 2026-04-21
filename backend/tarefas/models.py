from django.db import models
from usuarios.models import Usuario
# Create your models here.

# É aqui que são criados os modelos de tabelas do db.


class Tarefa(models.Model):
    STATUS_CHOICES = [
    ('ABERTA', 'Aberta'),
    ('EM_ANDAMENTO', 'Em andamento'),
    ('CONCLUIDA', 'Concluída'),
    ('CANCELADA', 'Cancelada'),
    ]

    titulo = models.CharField(max_length=255)
    descricao = models.TextField()
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='ABERTA')
    PRIORIDADE_CHOICES = [
        ('URGENTE','Urgente'),
        ('NAO_URGENTE', 'Nao_urgente'),
    ]
    prioridade = models.CharField(max_length=20, choices=PRIORIDADE_CHOICES, default='NAO_URGENTE')
    data_criacao = models.DateTimeField(auto_now_add=True)
    data_entrega = models.DateField()
    usuario_responsavel = models.ForeignKey(Usuario, null=True, on_delete=models.SET_NULL, verbose_name="Usuario Responsavel")
    def __str__(self):
        return self.titulo
