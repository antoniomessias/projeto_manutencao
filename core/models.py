from django.db import models
from django.contrib.auth.models import User

class Equipamento(models.Model):
    nome=models.CharField(max_length=100)
    codigo=models.CharField(max_length=50, unique=True)
    descricao=models.TextField()
    data_cadastro=models.DateTimeField(auto_now_add=True)
    def __str__(self): return self.nome

class Manutencao(models.Model):
    equipamento=models.ForeignKey(Equipamento, on_delete=models.CASCADE, related_name='manutencoes')
    titulo=models.CharField(max_length=100)
    descricao=models.TextField()
    data_manutencao=models.DateField()
    responsavel=models.ForeignKey(User, on_delete=models.SET_NULL, null=True)
    def __str__(self): return f"{self.equipamento.nome} - {self.titulo}"
