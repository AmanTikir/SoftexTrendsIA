import os
from src.config import carregar_configuracao
from src.prompt_builder import montar_prompt_black_friday
from src.llm_client import consultar_llm

def main():
    print("=== Guia Inteligente de Compras — Black Friday ===")
    produto = os.getenv("PRODUTO_TESTE", "Cafeteira elétrica")
    print(f"Produto pesquisado: {produto}")

    config = carregar_configuracao()
    mensagens = montar_prompt_black_friday(produto)

    print("\nAnalisando produto e gerando guia...\n")
    resultado = consultar_llm(mensagens, config)
    print(resultado)

if __name__ == "__main__":
    main()
