from django.db import models

# Create your models here.

class Usuario(models.Model):
    nome = models.CharField(max_length=250, verbose_name="Nome Usuario")
    email = models.EmailField(max_length=250, unique=True, verbose_name="Email")
    data_criacao = models.DateTimeField( auto_now_add=True)
    ativo = models.BooleanField(default=True)
    
    def __str__(self):
        return self.nome

