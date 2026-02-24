import uuid
import datetime
from decimal import Decimal
from django.db import models

# Create your models here.
class Lancamento(models.Model):
    class TipoLancamento(models.IntegerChoices):
        DEBITO = 1
        CREDITO = 2

    identificador_lancamento = models.UUIDField(primary_key=True, default=uuid.uuid4)
    nsu = models.UUIDField(null=True)
    valor_lancamento = models.DecimalField(max_digits=18, decimal_places=2)
    tipo_lancamento = models.IntegerField(choices=TipoLancamento)
    data_hora_lancamento = models.DateTimeField(auto_now=True)
    nome_responsavel = models.CharField()
    conta_lancamento = models.ForeignKey("conta.Conta", on_delete=models.PROTECT)
    saldo_lancamento = models.ForeignKey("saldoextrato.Saldo", on_delete=models.PROTECT)
    observacao = models.TextField()

    def obter_extrato(identificador_conta: uuid.UUID, data_inicial: datetime.datetime, data_final:datetime.datetime):
        return Lancamento.objects.filter(conta_lancamento__identificador_conta= identificador_conta, 
        data_hora_lancamento__range= (data_inicial, data_final))