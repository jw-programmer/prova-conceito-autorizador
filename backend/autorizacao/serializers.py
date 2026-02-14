from rest_framework import serializers

class TransacaoSerializer(serializers.Serializer):
    observacao = serializers.CharField()

class AutorizacaoSerializer(serializers.Serializer):
    transacao = TransacaoSerializer()
    nsu = serializers.UUIDField()
    data_execucao = serializers.DateTimeField()