from django.test import TestCase
from conta.models import Conta
from .models import Saldo

# Create your tests here.
class SaldoExtratoTeste(TestCase):

    def can_create_saldos(self):
        nova_conta = Conta.objects.create(
            nome_cliente="homen-aranha",
            tipo_cliente= Conta.TipoTitularidade.PESSOA_FISICA,
            identificador_cliente="dddghfhklfnky",
            agencia=1,
            numero_conta=1000,
            tipo_conta=Conta.TipoConta.CONTA_CORRENTE
        )

        ob = Saldo.objects.filter(conta=nova_conta)
        self.assertEqual(ob.count(), 3)

        for saldo in ob:
            with self.subTest(saldo.tipo_saldo):
                print(saldo.tipo_saldo)
                self.assertIsNotNone(saldo.tipo_saldo)

    def can_return_saldos(self):
        nova_conta = Conta.objects.create(
            nome_cliente="homen-aranha",
            tipo_cliente= Conta.TipoTitularidade.PESSOA_FISICA,
            identificador_cliente="dddghfhklfnky",
            agencia=1,
            numero_conta=1000,
            tipo_conta=Conta.TipoConta.CONTA_CORRENTE
        )

        ob = Saldo.get_all_saldo_by_conta(nova_conta.identificador_conta)
        self.assertEqual(ob.count(), 3)

        for saldo in ob:
            with self.subTest(saldo.tipo_saldo):
                print(saldo.tipo_saldo)
                self.assertIsNotNone(saldo.tipo_saldo)

