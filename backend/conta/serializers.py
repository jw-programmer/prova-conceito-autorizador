from rest_framework import serializers
from autorizacao import serializers as transacoes
from .models import Conta

class ContaSerializer(serializers.ModelSerializer):
    class Meta:
        model = Conta
        exclude = ['identificador_conta', 'tipo_conta', 'tipo_cliente']

class TransferenciaTransacaoSerializer(transacoes.TransacaoSerializer):
    conta_pagadora = ContaSerializer()
    conta_recebedora = ContaSerializer()
    valor = serializers.DecimalField(max_digits=18, decimal_places=2)