import datetime
import uuid
from decimal import Decimal
from rest_framework.decorators import api_view
from rest_framework.response import Response
from autorizacao.serializers import AutorizacaoSerializer
from autorizacao.exceptions import BusinessException
from autorizacao.transacao_autorizada import transacao
from .models import Conta
from .enums import CodigosTransacao
from .serializers import TransferenciaTransacaoSerializer


@api_view(['POST'])
def requisitar_transacao_interna(request):
    transacao = TransferenciaTransacaoSerializer(data=request.data)
    autorizacao = _executor_transacao_interna(CodigosTransacao.REALIZAR_TRANSGERENCIA_INTERNA.value, transacao)
    if autorizacao.is_valid():
        return Response(data=autorizacao.data)
    else:
        raise BusinessException("Erro no objeto de autorizacão retornado")
    

@transacao
def _executor_transacao_interna(codigo_transacao: int, transacao:TransferenciaTransacaoSerializer) -> AutorizacaoSerializer:
    if not transacao.is_valid():
        raise BusinessException(mensagem = "Formatacao de transaćão inválida")
        
    #Obter dados relevantes
    serial_pagador = transacao.data["conta_pagadora"]
    serial_recebedor = transacao.data["conta_recebedora"]
    valor_transacao = transacao.data["valor"]


    conta_pagador = Conta.obter_conta_por_metadados_conta(agencia = serial_pagador["agencia"], numero_conta = serial_pagador["numero_conta"])
    conta_recebedor = Conta.obter_conta_por_metadados_conta(agencia = serial_recebedor["agencia"], numero_conta = serial_recebedor["numero_conta"])

    #falta gerar os lanćamentos e dados de comprovante para ambas as operaćões
    conta_pagador.debitar(Decimal(valor_transacao))
    conta_recebedor.creditar(Decimal(valor_transacao))

    # gerando autorizacao
    return AutorizacaoSerializer(
            data={
                "transacao": transacao.data,
                "nsu": uuid.uuid4(),
                "data_execucao": datetime.datetime.now() 
                }
            )