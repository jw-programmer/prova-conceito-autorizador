import uuid
from decimal import Decimal
from django.db import models
from autorizacao.exceptions import BusinessException
from saldoextrato.models import Saldo
from saldoextrato.enums import TipoOperacao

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

    def obter_conta_por_metadados_conta(agencia: int, numero_conta: int):
        try:
            return Conta.objects.get(models.Q(agencia = agencia) & models.Q(numero_conta = numero_conta))
        except models.ObjectDoesNotExist:
            raise BusinessException(f"Conta não encontrada: agência: {agencia}, conta: {numero_conta}")

    def creditar(self, valor: Decimal):
        Saldo.update_saldo(valor, self.identificador_conta, Saldo.TipoSaldo.DISPONIVEL, TipoOperacao.CREDITO)

    def debitar(self, valor: Decimal):
        Saldo.update_saldo(valor, self.identificador_conta, Saldo.TipoSaldo.DISPONIVEL, TipoOperacao.DEBITO)

    def bloquear(self, valor, tipo_bloqueio: str):
        pass
    
