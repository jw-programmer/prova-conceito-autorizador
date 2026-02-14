import uuid
from uuid import UUID
from django.db import models
from django.db.models.signals import post_save
from django.dispatch import receiver

class Saldo(models.Model):
    class TipoSaldo(models.IntegerChoices):
        DISPONIVEL = 1
        BLOQUEADO_CAUTELAMENTE = 2
        BLOQUEADO_JURIDICAMENTE = 3

    saldo_id = models.UUIDField(primary_key=True, default=uuid.uuid4)
    valor = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    tipo_saldo = models.IntegerField(choices=TipoSaldo)
    data_atualizacao = models.DateTimeField(auto_now=True)
    conta = models.ForeignKey("conta.Conta", on_delete=models.PROTECT)

    @receiver(post_save, sender="conta.Conta")
    def _post_save_receiver(sender, instance, created, **kwargs):
        if created:
            Saldo.objects.create(conta = instance, tipo_saldo=Saldo.TipoSaldo.DISPONIVEL)
            Saldo.objects.create(conta = instance, tipo_saldo=Saldo.TipoSaldo.BLOQUEADO_CAUTELAMENTE)
            Saldo.objects.create(conta = instance, tipo_saldo=Saldo.TipoSaldo.BLOQUEADO_JURIDICAMENTE)

    def get_all_saldo_by_conta(identificador_conta: UUID) -> models.QuerySet:
        return Saldo.objects.filter(conta__identificador_conta = identificador_conta)