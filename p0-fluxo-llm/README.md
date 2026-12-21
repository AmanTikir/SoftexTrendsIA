# P0 — Primeiro Fluxo com LLM: Guia Prático de Compras para Black Friday

Projeto desenvolvido para o Programa de Capacitação em Desenvolvimento de Agentes de IA (Bloco 0 / P0).

## 1. Problema Escolhido e Público-Alvo
Um consumidor com dificuldade para filtrar informações técnicas (como idosos ou pessoas leigas) precisa transformar o nome de um produto que deseja comprar na Black Friday em um guia prático de decisão de compra (o que observar, tipos, marcas confiáveis, faixa de preço e alertas de pegadinhas), evitando jargões e promoções enganosas.

## 2. Por que usar um LLM?
O problema exige interpretação de linguagem natural (entender qualquer nome de produto digitado livremente) e geração de texto explicativo adaptado ao público. Uma regra fixa (if/else) não cobriria a variedade de produtos do mercado com a mesma flexibilidade didática.

## 3. Limites do Projeto
- Não consulta preços em tempo real na internet nem verifica estoque de lojas específicas.
- As faixas de preço e marcas refletem o conhecimento geral do modelo institucional configurado.
- Se o servidor institucional da Devel estiver indisponível, o programa encerra com aviso amigável sem gerar o guia.

## 4. Estrutura do Projeto
- .env.example          (Modelo de variáveis de ambiente, sem segredos)
- .gitignore            (Impede o envio do .env, venv/ e caches ao Git)
- requirements.txt      (Bibliotecas Python necessárias)
- README.md             (Instruções de instalação, uso e testes)
- RELATORIO_EXECUCAO.md (Decisões técnicas, testes e declaração de IA)
- main.py               (Orquestração do fluxo principal)
- src/config.py         (Carregamento e validação do .env)
- src/exceptions.py     (Exceções personalizadas da aplicação)
- src/prompt_builder.py (Validação da entrada e montagem do prompt)
- src/llm_client.py     (Chamada à API da Devel com tratamento de erros)
- tests/test_intermediario.py (Testes automatizados locais com mocks)

## 5. Como Instalar, Configurar e Executar (Reprodutibilidade)

Pré-requisitos: Python 3.10 ou superior e Git.

### No Linux (Terminal / Bash):
1. git clone https://github.com/AmanTikir/SoftexTrendsIA.git
2. cd SoftexTrendsIA/p0-fluxo-llm
3. python3 -m venv venv
4. source venv/bin/activate
5. pip install -r requirements.txt
6. cp .env.example .env
7. Preencha DEVEL_BASE_URL, DEVEL_API_KEY e DEVEL_MODEL_NAME no arquivo .env
8. python main.py

### No Windows (PowerShell):
1. git clone https://github.com/AmanTikir/SoftexTrendsIA.git
2. cd SoftexTrendsIA\p0-fluxo-llm
3. python -m venv venv
4. .\venv\Scripts\Activate.ps1
5. pip install -r requirements.txt
6. Copy-Item .env.example .env
7. Preencha DEVEL_BASE_URL, DEVEL_API_KEY e DEVEL_MODEL_NAME no arquivo .env
8. python main.py

## 6. Testes: Simulados vs. Reais
- Testes Simulados (pytest -v): rodam localmente sem depender do servidor da Devel estar online. Validam credencial ausente, entrada vazia, montagem do prompt e falhas de conexão simuladas.
- Testes Reais (python main.py): feitos manualmente com acesso ao servidor institucional da Devel (qwen3.5:9b-q4_K_M) para validar a resposta real ou o aviso amigável de indisponibilidade.
