import uuid
from django.db import models

# Create your models here.
class Transacao(models.Model):
   """
   Classe que irá armazenar as transacões bancárias para gerar log. Se Existir a necessidade de LOG, será cadasatrada nessa classe
   """ 
   ttrcod = models.IntegerField(primary_key= True, 
   verbose_name="Código único para cada transacão. Deve ser inserido na mão.")
   
   caminho_transacao = models.TextField(verbose_name="Path para classe que contêm a transacão")

   caminho_autorizacao = models.TextField(verbose_name="path para classe que contêm a autorizacão")

   caminho_executor = models.TextField(verbose_name="path para clase que contêm o executor")

   transacao_habilitada = models.BooleanField(verbose_name="Se true, transacão pode ser chamada") 

class LogTransacao(models.Model):
    """
    Classe que irá armazer os Logs de transaćão, status da Autorizaćão e  data da execućão
    """

    class statusAutorizacao(models.IntegerChoices):
       SUCESSO = 0
       FALHA = 1
    """
    Pequeno enum para gerênciar o sucesso ou fracasso da transaćão
    """

    nsucod = models.UUIDField(primary_key = True, default=uuid.uuid4)

    ttr = models.ManyToManyField(Transacao)

    status = models.IntegerField(choices=statusAutorizacao,
    verbose_name="Status de execućão da transaćão")

    parametros_transacao = models.JSONField()

    data_execucao = models.DateTimeField(auto_now = True)