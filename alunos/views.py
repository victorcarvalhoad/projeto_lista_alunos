from django.shortcuts import render, redirect, get_object_or_404
from .models import Aluno
from .forms import AlunoForm

def lista_alunos(request):
    q = request.GET.get("q")
    if q:
        alunos = Aluno.objects.filter(nome__icontains=q)
    else:
        alunos = Aluno.objects.all().order_by("-id")

    return render(request, "lista_alunos.html", {"alunos": alunos, "q": q})

# 🔹 Novo aluno
def novo_aluno(request):
    if request.method == 'POST':
        form = AlunoForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('lista_alunos')
    else:
        form = AlunoForm()
    return render(request, 'alunos/novo_aluno.html', {'form': form})

# 🔹 Editar aluno
def editar_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == "POST":
        aluno.nome = request.POST.get("nome")
        aluno.email = request.POST.get("email")
        aluno.produto_favorito = request.POST.get("produto_favorito")
        aluno.save()
        return redirect("lista_alunos")

    return render(request, "form_aluno.html", {"aluno": aluno})

def excluir_aluno(request, id):
    aluno = get_object_or_404(Aluno, id=id)

    if request.method == "POST":
        aluno.delete()
        return redirect("lista_alunos")

    return render(request, "confirmar_exclusao.html", {"aluno": aluno})
