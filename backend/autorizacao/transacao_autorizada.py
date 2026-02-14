from django.db import models
from .models import Transacao, LogTransacao
from .exceptions import BusinessException
from .serializers import TransacaoSerializer, AutorizacaoSerializer

def transacao(func: AutorizacaoSerializer) :
    def wrapper(codigo_transacao: int, transacao: TransacaoSerializer):
        try:
            # verificar se transaćão está cadastrada
            print("Transaćao recebida, verificando dispnibilidade")
            ttr_atual = Transacao.objects.get(models.Q(ttrcod=codigo_transacao) & models.Q(transacao_habilitada=True))
            # Transaćao e executa
            print("executando transacão")
            aut = func(codigo_transacao, transacao)
            #Um sucesso, logo, grava log:
            print("gravando log da transacao")
            log = LogTransacao(status=0, parametros_transacao=transacao.get_initial())
            log.save()

            log.ttr.add(ttr_atual)
            log.save()

            return aut
        except models.ObjectDoesNotExist:
            ## Trocar por logs
            print("transaćão não foi cadastrada ou está desabilitada.")
            raise BusinessException("Transaćão não foi cadastrada ou está desabilitada.")
        except Exception as e:
            print(e.with_traceback)
            ttr_atual = Transacao.objects.get(ttrcod=codigo_transacao)

            log = LogTransacao(status=1, parametros_transacao=transacao.get_initial())
            log.save()

            log.ttr.add(ttr_atual)
            log.save()

            print("Transaćão executada com falhas")
            raise BusinessException("Transaćão executada com falhas")
    return wrapper