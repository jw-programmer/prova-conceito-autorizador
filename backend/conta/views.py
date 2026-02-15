import datetime
from rest_framework.decorators import api_view
from rest_framework.response import Response
from autorizacao.serializers import AutorizacaoSerializer
from autorizacao.transacao_autorizada import transacao
from .models import Conta
from .enums import CodigosTransacao
from.serializers import TransferenciaTransacaoSerializer

@api_view(['POST'])
def requisitar_transacao_interna(request):
    transacao = request.data
    autorizacao = _executor_transacao_interna(CodigosTransacao.REALIZAR_TRANSGERENCIA_INTERNA.value, transacao)
    return Response(autorizacao)

@transacao
def _executor_transacao_interna(codigo_transacao: int, transacao:TransferenciaTransacaoSerializer) -> AutorizacaoSerializer:
 #Obter dados relevantes
 serial_pagador = transacao.data.get("conta_pagadora")
 serial_recebedor = transacao.data.get("conta_recebedora")
 valor_transacao = transacao.data.get("valor")


 conta_pagador = Conta.obter_conta_por_metadados_conta(agencia = serial_pagador.data.get("agencia"), numero_conta = serial_pagador.data.get("numero_conta"))
 conta_recebedor = Conta.obter_conta_por_metadados_conta(agencia = serial_recebedor.data.get("agencia"), numero_conta = serial_recebedor.data.get("numero_conta"))

 #falta gerar os lanćamentos e dados de comprovante para ambas as operaćões
 conta_pagador.debitar(valor_transacao)

 conta_recebedor.creditar(valor_transacao)

 # gerando autorizacao
 return AutorizacaoSerializer(
        data={
               "transacao": transacao,
               "nsu": codigo_transacao,
               "data_execucao": datetime.datetime.now() 
             }
        )