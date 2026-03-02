import datetime
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4
from autorizacao.transacao_autorizada import transacao
from autorizacao.exceptions import BusinessException
from .models import Lancamento
from .serializers import SolicticaoExtratoSerializer, AutorizacaoExtratoSerializer, LancamentoSerializer

@transacao
def _executor_extrato_pdf(codigo_transacao: int, transacao:SolicticaoExtratoSerializer, **kwargs):
    if not transacao.is_valid():
            raise BusinessException(mensagem = "Formatacao de transaćão inválida")
    
    # Criando documento
    myCanvas = canvas.Canvas(f'extrato de {transacao.data["data_inicial"]} - {transacao.data["data_final"]}.pdf', pagesize=A4)
    width, height = A4

    

@transacao
def _executor_obter_extrato_lancamentos(codigo_transacao: int, transacao:SolicticaoExtratoSerializer, **kwargs) -> AutorizacaoExtratoSerializer:
        
        if not transacao.is_valid():
            raise BusinessException(mensagem = "Formatacao de transaćão inválida")

        lancamentos = Lancamento.obter_extrato(identificador_conta= transacao.data["identificador_conta"], 
        data_inicial= datetime.datetime.fromisoformat(transacao.data["data_inicial"]),
        data_final= datetime.datetime.fromisoformat(transacao.data["data_final"]))

        lancamentos_serializados = LancamentoSerializer(instance=lancamentos, many=True)

        response = AutorizacaoExtratoSerializer(data={
                "lancamentos": lancamentos_serializados.data,
                "transacao": transacao.data,
                "nsu": kwargs["nsu"],
                "data_execucao": datetime.datetime.now() 
                })
        
        if(response.is_valid()):
            return response
        else:
            raise BusinessException("Problemas na mensagem de autorizacao")