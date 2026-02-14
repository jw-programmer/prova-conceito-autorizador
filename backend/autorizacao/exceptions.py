class BusinessException(Exception):
  def __init__(self, mensagem="Regra de negócio inválida"):
    self.mensagem = mensagem
