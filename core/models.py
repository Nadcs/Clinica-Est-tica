from django.db import models

class FichaBotox(models.Model):
    nome = models.CharField(max_length=100)
    data_nascimento = models.DateField()
    rg = models.CharField(max_length=20)
    cpf = models.CharField(max_length=20)
    telefone = models.CharField(max_length=20)
    endereco = models.TextField()

    alergia = models.BooleanField()
    hepatite = models.BooleanField()
    hiv = models.BooleanField()
    gravida = models.BooleanField()
    amamentando = models.BooleanField()
    diabetes = models.BooleanField()
    hipertensao = models.BooleanField()

    aceitou_termo = models.BooleanField()

    data_envio = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.nome