from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from django.urls import reverse_lazy
from django.contrib.auth.models import User
import plotly.express as px
from core.forms import EquipamentoForm, ManutencaoForm
from core.models import Equipamento, Manutencao

# -------------------------------
# LOGIN
# -------------------------------
def login_view(request):
    if request.method == 'POST':
        u = authenticate(
            request,
            username=request.POST['username'],
            password=request.POST['password']
        )

        if u:
            login(request, u)
            return redirect('/')   

        return render(request, 'core/login.html', {
            'error': 'Credenciais inválidas'
        })

    return render(request, 'core/login.html')


# -------------------------------
# LOGOUT
# -------------------------------
def logout_view(request):
    logout(request)
    return redirect('login')

# -------------------------------
# CRIAR USUÁRIO
# -------------------------------
def register_view(request):
    if request.method == 'POST':
        username = request.POST.get("username")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            return render(request, 'core/registro.html', {
                'error': 'Usuário já existe.'
            })

        User.objects.create_user(username=username, password=password)

        return redirect('login')

    return render(request, 'core/registro.html')

# -------------------------------
# HOME (DASHBOARD)
# -------------------------------
@login_required
def home(request):
    manutencoes = Manutencao.objects.all()

    if manutencoes:
        df = [
            {'equipamento': m.equipamento.nome, 'data': m.data_manutencao}
            for m in manutencoes
        ]

        fig = px.histogram(df, x='equipamento')
        grafico = fig.to_html(full_html=False)
    else:
        grafico = ""

    return render(request, 'core/dashboard.html', {
        'grafico': grafico
    })


# ---------------------------------------------------------
# CRUD DE EQUIPAMENTOS
# ---------------------------------------------------------

class EquipamentoListView(ListView):
    model = Equipamento
    template_name = 'core/equipamento_list.html'


class EquipamentoDetailView(DetailView):
    model = Equipamento
    template_name = 'core/equipamento_detail.html'


class EquipamentoCreateView(CreateView):
    model = Equipamento
    form_class = EquipamentoForm
    template_name = 'core/equipamento_form.html'
    success_url = reverse_lazy('equipamentos')


class EquipamentoUpdateView(UpdateView):
    model = Equipamento
    form_class = EquipamentoForm
    template_name = 'core/equipamento_form.html'
    success_url = reverse_lazy('equipamentos')


class EquipamentoDeleteView(DeleteView):
    model = Equipamento
    template_name = 'core/confirm_delete.html'
    success_url = reverse_lazy('equipamentos')


# ---------------------------------------------------------
# CRUD DE MANUTENÇÕES
# ---------------------------------------------------------
class ManutencaoListView(ListView):
    model = Manutencao
    template_name = 'core/manutencao_list.html'
    context_object_name = 'manutencoes'


class ManutencaoCreateView(CreateView):
    model = Manutencao
    form_class = ManutencaoForm
    template_name = 'core/manutencao_form.html'
    success_url = reverse_lazy('manutencoes')

    def form_invalid(self, form):
        print("FORM ERRO:", form.errors)
        return super().form_invalid(form)

