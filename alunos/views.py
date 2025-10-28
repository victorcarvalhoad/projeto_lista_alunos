from django.shortcuts import render, redirect
from django.views.decorators.http import require_http_methods
from alunos.models import Aluno

def lista_alunos(request):
    filtro = request.GET.get('q', '').strip()
    alunos = Aluno.objects.order_by('id')
    if filtro:
        alunos = alunos.filter(nome__icontains=filtro)

    contexto = {
        'alunos': alunos,
        'q': filtro,
    }
    return render(request, 'lista_alunos.html', contexto)

def formulario_aluno(request):
    return render(request, 'formulario_aluno.html')

@require_http_methods(["POST"])
def cadastrar_aluno(request):
    nome = request.POST.get('nome')
    idade = request.POST.get('idade')
    email = request.POST.get('email')

    if nome and idade and email:
        Aluno.objects.create(
            nome=nome,
            idade=idade,
            email=email
        )
        return redirect('lista_alunos')

    return redirect('novo_aluno')
