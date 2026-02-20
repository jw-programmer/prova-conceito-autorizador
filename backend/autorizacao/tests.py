import datetime
from django.test import TestCase
from .models import Transacao, LogTransacao
from .serializers import TransacaoSerializer, AutorizacaoSerializer
from .exceptions import BusinessException
from .transacao_autorizada import transacao

# Create your tests here.
class TransacaoTest(TestCase):
    def setUp(self):
        Transacao.objects.create(ttrcod=1, 
        caminho_transacao="autorizacao.serializer.Transacao", 
        caminho_autorizacao="autorizacao.serializer.Autorizacao", 
        caminho_executor="autorizacao.controller.Trasancao", 
        transacao_habilitada=True)

    def test_can_execute_transacation(self):
        """um método executado com o decorator, preenche o Log Corretamente"""
        @transacao
        def metodo_teste(codigo_ttr, transacaoSerializer, **kwargs):
            return AutorizacaoSerializer(
                data={
                    "transacao": 1,
                    "nsu": 0,
                    "data_execucao": datetime.datetime.now() 
                    }
            )
        transacao_pedido = TransacaoSerializer(
            data={"observacao": "Vamos ser se funciona"}
        )
        metodo_teste(1, transacao_pedido)
        nsu = LogTransacao.objects.first()
        self.assertIsNotNone(nsu, "Não funcionou")
        self.assertEqual(nsu.status, 0, "Status não bateu.")
        self.assertDictEqual({"observacao": "Vamos ser se funciona"}, nsu.parametros_transacao)

    def test_can_cath_non_saved_transacation(self):
        """um método para verificar se pega uma transaćào não cadastrada"""
        @transacao
        def metodo_teste(codigo_ttr, transacaoSerializer):
            return AutorizacaoSerializer(
                data={
                    "transacao": 1,
                    "nsu": 0,
                    "data_execucao": datetime.datetime.now() 
                    }
            )
        transacao_pedido = TransacaoSerializer(
            data={"observacao": "Vamos ser se funciona"}
        )
        with self.assertRaises(BusinessException) as e:
            metodo_teste(2, transacao_pedido)
            self.assertEqual(e.mensagem, "Transaćão não foi cadastrada ou está desabilitada.")

    def test_can_cath_non_activeted_transacation(self):
        """um método para verificar se pega uma transaćào desabilitada"""

        ttr = Transacao.objects.get(ttrcod=1)
        ttr.transacao_habilitada=False
        ttr.save()

        @transacao
        def metodo_teste(codigo_ttr, transacaoSerializer):
            return AutorizacaoSerializer(
                data={
                    "transacao": 1,
                    "nsu": 0,
                    "data_execucao": datetime.datetime.now() 
                    }
            )
        transacao_pedido = TransacaoSerializer(
            data={"observacao": "Vamos ser se funciona"}
        )
        with self.assertRaises(BusinessException) as e:
            metodo_teste(1, transacao_pedido)
            self.assertEqual(e.mensagem, "Transaćão não foi cadastrada ou está desabilitada.")
    
    def test_can_cath_some_exception_transacation(self):
        """um método para verificar se pega uma transaćào não cadastrada"""
        @transacao
        def metodo_teste(codigo_ttr, transacaoSerializer):
            raise Exception()
        transacao_pedido = TransacaoSerializer(
            data={"observacao": "Vamos ser se funciona"}
        )
        with self.assertRaises(BusinessException) as e:
            metodo_teste(1, transacao_pedido)
            self.assertEquals(e.mensagem, "Transaćão executada com falhas")

        nsu = LogTransacao.objects.first()
        self.assertIsNotNone(nsu, "Não funcionou")
        self.assertEqual(nsu.status, 1, "Status não bateu.")
        
    
