from django.urls import path
from . import views

urlpatterns = [
    path('', views.lista_alunos, name='lista_alunos'),
    path('novo/', views.formulario_aluno, name='novo_aluno'),
    path('criar/', views.criar_aluno, name='cadastrar_aluno'),
]
