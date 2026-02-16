from decimal import Decimal
from django.test import TestCase
from rest_framework.test import APIClient
from .models import Conta
from .serializers import TransferenciaTransacaoSerializer
from saldoextrato.models import Saldo
from autorizacao.models import Transacao

# Create your tests here.
class ContaTest(TestCase):
     def setUp(self):
        self.nova_conta = Conta.objects.create(
            nome_cliente="homen-aranha",
            tipo_cliente= Conta.TipoTitularidade.PESSOA_FISICA,
            identificador_cliente="85500153005",
            agencia=1,
            numero_conta=1000,
            tipo_conta=Conta.TipoConta.CONTA_CORRENTE
        )

        self.nova_pagadora = Conta.objects.create(
            nome_cliente="vingadores",
            tipo_cliente= Conta.TipoTitularidade.PESSOA_JURIDICA,
            identificador_cliente="13209875000140",
            agencia=3,
            numero_conta=2000,
            tipo_conta=Conta.TipoConta.CONTA_CORRENTE
        )

        self.saldos = Saldo.objects.filter(conta=self.nova_conta)
        self.saldos_pagadores = Saldo.objects.filter(conta=self.nova_pagadora)

        Transacao.objects.create(ttrcod=1, 
        caminho_transacao="autorizacao.serializer.Transacao", 
        caminho_autorizacao="autorizacao.serializer.Autorizacao", 
        caminho_executor="autorizacao.controller.Trasancao", 
        transacao_habilitada=True)

     def test_can_get_saldo_disponivel(self):
        disponivel = self.saldos.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel.valor = 100.00
        disponivel.save()

        self.assertEqual(self.nova_conta.saldo_disponivel, 100.00)

     def test_can_creditar_em_conta(self):
        disponivel = self.saldos.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel.valor = 100.00
        disponivel.save()

        self.nova_conta.creditar(Decimal('250.55'))

        self.assertEqual(self.nova_conta.saldo_disponivel, Decimal('350.55'))        
      
     def test_can_debitar_em_conta(self):
        disponivel = self.saldos.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel.valor = 100.00
        disponivel.save()

        self.nova_conta.debitar(Decimal('55.00'))

        self.assertEqual(self.nova_conta.saldo_disponivel, Decimal('45.00'))

     def test_executar_transacao_url(self):
        disponivel = self.saldos.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel.valor = 100.00
        disponivel.save()

        disponivel_pagador = self.saldos_pagadores.get(tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
        disponivel_pagador.valor = 1000000.00
        disponivel_pagador.save()

        request_body = {
         "conta_pagadora": {
            "nome_cliente": "Tony Stark",
            "identificador_cliente": "13209875000140",
            "agencia": 3,
            "numero_conta": 2000
         },
         "conta_recebedora": {
            "nome_cliente": "Peter Parker",
            "identificador_cliente": "85500153005",
            "agencia": 1,
            "numero_conta": 1000
         },
         "valor": "5000.00",
         "observacao": "Salário pela luta em NY"
        }

        client = APIClient()
        client.post('/contas/', request_body, format='json')

        self.assertEqual(self.nova_conta.saldo_disponivel, 5100.00)