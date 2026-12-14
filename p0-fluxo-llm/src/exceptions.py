class ErroFluxoP0(Exception):
    """Exceção base para erros controlados da aplicação."""
    pass

class ErroConfiguracao(ErroFluxoP0):
    """Lançada quando variáveis obrigatórias no .env estão ausentes ou inválidas."""
    pass

class ErroEntradaUsuario(ErroFluxoP0):
    """Lançada quando o nome do produto informado é vazio ou inválido."""
    pass

class ErroComunicacaoLLM(ErroFluxoP0):
    """Lançada quando o servidor da Devel está indisponível, dá timeout ou retorna erro."""
    pass
