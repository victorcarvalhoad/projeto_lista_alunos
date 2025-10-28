from django.views.decorators.http import require_http_methods
from django.shortcuts import render
from app.models import Aluno


def lista_alunos(request):
    alunos = Aluno.objects.order_by('-criado_em')
    context = {'alunos': alunos}
    return render(request, 'lista.html', context)

@require_http_methods(['GET'])
def formulario_aluno(request):
    return render(request, 'novo_aluno.html')

@require_http_methods(['POST'])
def cadastrar_aluno(request):
    nome = request.POST.get['nome']
    matricula = request.POST.get['matricula']

    if nome and matricula:
        Aluno.objects.create(nome=nome, matricula=matricula)
        return redirect('lista')
    contexto = {'erro': 'Preencha nome e matricula corretamente'}
    return render(request, 'novo_aluno.html', contexto)