from django.db import models
from app.models import Aluno
from alunos.models import Aluno

class Aluno(models.Model):
    nome = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    produto_favorito = models.ForeignKey(Aluno, on_delete=models.SET_NULL, null=True, blank=True) # ALTERAR
    criado_em = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f'{self.nome} - {self.email}'
