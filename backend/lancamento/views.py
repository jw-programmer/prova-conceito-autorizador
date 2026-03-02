import datetime
from rest_framework.views import APIView
from rest_framework.response import Response
from .models import Lancamento
from .serializers import SolicticaoExtratoSerializer, AutorizacaoExtratoSerializer, LancamentoSerializer
from .executores import _executor_obter_extrato_lancamentos
from autorizacao.exceptions import BusinessException

class LancamentoView(APIView):
    def get(self, request, format=None):
        transacao = SolicticaoExtratoSerializer(data= request.query_params.dict())
        autorizacao = _executor_obter_extrato_lancamentos(2, transacao)
        return Response(data=autorizacao.initial_data)

class LancamentoSaldoView(APIView):
    def post(self, request, format=None):
        transacao = SolicticaoExtratoSerializer(data = request.data)
        autorizacao = _executor_obter_extrato_lancamentos(2, transacao)
        return Response(data=autorizacao.initial_data)