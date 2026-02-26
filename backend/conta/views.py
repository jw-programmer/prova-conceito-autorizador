import datetime
import uuid
from decimal import Decimal
from rest_framework.decorators import api_view
from rest_framework.response import Response
from autorizacao.serializers import AutorizacaoSerializer
from autorizacao.exceptions import BusinessException
from autorizacao.transacao_autorizada import transacao
from lancamento.models import Lancamento
from saldoextrato.models import Saldo
from .models import Conta
from .enums import CodigosTransacao
from .serializers import TransferenciaTransacaoSerializer


@api_view(['POST'])
def requisitar_transacao_interna(request):
    transacao = TransferenciaTransacaoSerializer(data=request.data)
    autorizacao = _executor_transacao_interna(CodigosTransacao.REALIZAR_TRANSGERENCIA_INTERNA.value, transacao)
    return Response(data=autorizacao.data)
    

@transacao
def _executor_transacao_interna(codigo_transacao: int, transacao:TransferenciaTransacaoSerializer, **kwargs) -> AutorizacaoSerializer:
    if not transacao.is_valid():
        raise BusinessException(mensagem = "Formatacao de transaćão inválida")
        
    #Obter dados relevantes
    serial_pagador = transacao.data["conta_pagadora"]
    serial_recebedor = transacao.data["conta_recebedora"]
    valor_transacao = transacao.data["valor"]


    conta_pagador = Conta.obter_conta_por_metadados_conta(agencia = serial_pagador["agencia"], numero_conta = serial_pagador["numero_conta"])
    conta_recebedor = Conta.obter_conta_por_metadados_conta(agencia = serial_recebedor["agencia"], numero_conta = serial_recebedor["numero_conta"])

    decimal_valor_transacao = Decimal(valor_transacao)

    conta_pagador.debitar(decimal_valor_transacao)
    Lancamento.objects.create(
        nsu = kwargs["nsu"],
        conta_lancamento = conta_pagador,
        saldo_lancamento = Saldo.get_all_saldo_by_conta(conta_pagador.identificador_conta).get(tipo_saldo = Saldo.TipoSaldo.DISPONIVEL),
        valor_lancamento = decimal_valor_transacao,
        tipo_lancamento = Lancamento.TipoLancamento.DEBITO,
        nome_responsavel = serial_recebedor["nome_cliente"],
        observacao = transacao.data["observacao"]
    )

    conta_recebedor.creditar(decimal_valor_transacao)
    Lancamento.objects.create(
        nsu = kwargs["nsu"],
        conta_lancamento = conta_recebedor,
        saldo_lancamento = Saldo.get_all_saldo_by_conta(conta_recebedor.identificador_conta).get(tipo_saldo = Saldo.TipoSaldo.DISPONIVEL),
        valor_lancamento = decimal_valor_transacao,
        tipo_lancamento = Lancamento.TipoLancamento.CREDITO,
        nome_responsavel = serial_pagador["nome_cliente"],
        observacao = transacao.data["observacao"]
    )

    # gerando autorizacao
    response =  AutorizacaoSerializer(
            data={
                "transacao": transacao.initial_data,
                "nsu": kwargs["nsu"],
                "data_execucao": datetime.datetime.now() 
                }
            )

    if response.is_valid():
        return response
    else:
        raise BusinessException("Erro no objeto de autorizacão retornado")