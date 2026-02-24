import datetime
from rest_framework import serializers
from .models import Lancamento
from autorizacao import serializers as transacoes

class LancamentoSerializer(serializers.ModelSerializer):
    class Meta:
        model = Lancamento
        exclude = ['saldo_lancamento']

class SolicticaoExtratoSerializer(transacoes.TransacaoSerializer):
    identificador_conta = serializers.UUIDField(required = True)
    data_inicial = serializers.DateTimeField(default=datetime.datetime.now() - datetime.timedelta(days= 180))
    data_final = serializers.DateTimeField(default=datetime.datetime.now())

    def validate(self, data):
        if data['data_inicial'] > data['data_final']:
            raise serializers.ValidationError("Data final deve ser maior que inicial")

        max_days = data['data_final'] - data['data_inicial']

        if max_days.days > 180 :
            raise serializers.ValidationError("Diferenca máxima de 180 dias")
            
        return data

class AutorizacaoExtratoSerializer(transacoes.AutorizacaoSerializer):
    lancamentos = LancamentoSerializer(many=True, read_only=True)