from django.contrib import admin
from .models import Transacao, LogTransacao

# Register your models here.
admin.site.register(Transacao)
admin.site.register(LogTransacao)