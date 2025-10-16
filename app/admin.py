from django.contrib import admin
from app.models import Aluno

@admin.register(Aluno)
class AlunoAdmin(admin.ModelAdmin):
    list_display = ('nome', 'matricula', 'criado_em') # define as colunas visíveis
    search_fields = ('nome',) # ativa uma barra de busca
    list_filter = ('criado_em',) # cria um filtro