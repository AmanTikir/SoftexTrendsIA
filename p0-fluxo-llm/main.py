import os
import sys
from src.config import carregar_configuracao
from src.prompt_builder import construir_mensagens
from src.llm_client import consultar_llm
from src.exceptions import ErroFluxoP0

def obter_entrada_produto() -> str:
    """Lê o produto da variável PRODUTO_TESTE (se definida) ou solicita no terminal."""
    produto_env = os.getenv("PRODUTO_TESTE", "").strip()
    if produto_env:
        print(f"Produto carregado via ambiente: {produto_env}")
        return produto_env
    return input("Digite o nome do produto que deseja avaliar na Black Friday: ")

def executar_fluxo() -> int:
    """Executa o fluxo completo e retorna código de saída (0 = sucesso, 1 = erro tratado)."""
    try:
        config = carregar_configuracao()
        produto = obter_entrada_produto()
        mensagens = construir_mensagens(produto)
        
        print("\nConsultando o guia de compras no modelo institucional...\n")
        guia = consultar_llm(mensagens, config)
        
        print("=== GUIA PRÁTICO DE DECISÃO DE COMPRA ===")
        print(guia)
        print("=========================================")
        return 0

    except ErroFluxoP0 as erro:
        print(f"\n[AVISO] {erro}", file=sys.stderr)
        return 1
    except KeyboardInterrupt:
        print("\nExecução interrompida pelo usuário.", file=sys.stderr)
        return 1

if __name__ == "__main__":
    sys.exit(executar_fluxo())
