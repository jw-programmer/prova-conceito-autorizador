import uuid
from django.db import models
from saldoextrato.models import Saldo

class Conta(models.Model):
    """
    
    """
    class TipoConta(models.Choices):
        CONTA_CORRENTE = "CC"
        CONTA_POUPANCA = "CA"

    class TipoTitularidade(models.Choices):
        PESSOA_FISICA = "PF"
        PESSOA_JURIDICA = "PJ"

    identificador_conta = models.UUIDField(primary_key=True, default=uuid.uuid4)
    nome_cliente = models.CharField(max_length=255)
    tipo_cliente = models.CharField(max_length=2, choices=TipoTitularidade)
    identificador_cliente = models.CharField(max_length=15)
    agencia = models.CharField(max_length=5)
    numero_conta = models.IntegerField()
    tipo_conta = models.CharField(max_length=2, choices=TipoConta)

    @property
    def saldo_disponivel(self):
        return Saldo.get_all_saldo_by_conta(self.identificador_conta).get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL).valor

    @property
    def saldo_bloqueado_cautelamente(self):
        return Saldo.get_all_saldo_by_conta(self.identificador_conta).get(tipo_saldo=Saldo.TipoSaldo.BLOQUEADO_CAUTELAMENTE).valor

    @property
    def saldo_bloqueado_judicialmente(self):
        return Saldo.get_all_saldo_by_conta(self.identificador_conta).get(tipo_saldo=Saldo.TipoSaldo.BLOQUEADO_JURIDICAMENTE).valor

    def creditar(self, valor):
        pass

    def debitar(self, valor):
        pass

    def bloquear(self, valor, tipo_bloqueio: str):
        pass
    
