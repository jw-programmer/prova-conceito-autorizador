from django.test import TestCase
from .models import Conta
from saldoextrato.models import Saldo

# Create your tests here.
class ContaTest(TestCase):
     def setUp(self):
        self.nova_conta = Conta.objects.create(
            nome_cliente="homen-aranha",
            tipo_cliente= Conta.TipoTitularidade.PESSOA_FISICA,
            identificador_cliente="dddghfhklfnky",
            agencia=1,
            numero_conta=1000,
            tipo_conta=Conta.TipoConta.CONTA_CORRENTE
        )

        self.saldos = Saldo.objects.filter(conta=self.nova_conta)

     def test_can_get_saldo_disponivel(self):
        disponivel = self.saldos.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel.valor = 100.00
        disponivel.save()

        self.assertEqual(self.nova_conta.saldo_disponivel, 100.00)