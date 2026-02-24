from django.urls import path
from .views import LancamentoView

urlpatterns = [
    path('extrato', LancamentoView.as_view(), name="extrato_virtual")
]
