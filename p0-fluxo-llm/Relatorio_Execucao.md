O relatório deverá ser curto e objetivo.

Evolução por nível
Explique brevemente:

o que foi construído no Básico;
o que foi acrescentado no Intermediário;
o que foi acrescentado no Avançado.
Decisões principais
Registre de duas a cinco decisões relevantes.

Para cada decisão, informe:

decisão tomada;
alternativa considerada;
justificativa.
Testes e resultados
Apresente uma tabela como:

Teste	Entrada ou situação	Resultado esperado	Resultado obtido
Inclua testes de sucesso e de falha.

Falhas e limitações
Descreva pelo menos uma dificuldade, falha ou limitação real encontrada.

Explique:

o que aconteceu;
como foi identificado;
como foi tratado;
por que permanece, quando não tiver sido corrigido.
Uso de IA no desenvolvimento
Registre apenas as interações que influenciaram de forma relevante o código, os testes, a documentação ou as decisões.

Informe:

ferramenta utilizada;
tarefa delegada;
resultado aproveitado;
correções ou alterações realizadas;
forma de verificação.
Não é necessário reproduzir conversas completas.

Reflexão final
Explique brevemente:

principal aprendizado;
competência mais desenvolvida;
aspecto que ainda precisa ser aprimorado.

Recomeça aqui
Recomeça aqui
Recomeça aqui
Recomeça aqui
Recomeça aqui

# Relatório de Execução — P0 (Primeiro Fluxo com LLM)

## 1. Evolução Incremental
- **`p0-basico`**: Implementação do núcleo funcional conectando ao modelo institucional da Devel (`qwen3.5:9b-q4_K_M`) via SDK `openai`.
- **`p0-intermediario`**: Refatoração em módulos (`config.py`, `exceptions.py`, `prompt_builder.py`, `llm_client.py`), criação da suíte de testes unitários com `pytest` e integração via branch + Pull Request no GitHub.
- **`p0-avancado`**: Remoção de `.env` do versionamento, atualização de `.env.example` e `requirements.txt`, documentação completa no `README.md` e consolidação deste relatório.

## 2. Principais Decisões Técnicas
- **SDK `openai` com `base_url` customizada:** Escolhido por compatibilidade direta com o servidor da Devel e por já fornecer exceções tipadas (`APIConnectionError`, `APITimeoutError`, `AuthenticationError`).
- **Exceções personalizadas (`src/exceptions.py`):** Impede que *stack traces* técnicos ou chaves vazem no terminal do usuário final.
- **Testes com Mocks (`unittest.mock`):** Permite testar cenários de falha (como indisponibilidade do servidor) de forma rápida e sem depender da estabilidade da rede institucional.

## 3. Testes Realizados (Reais vs. Simulados)
- **Testes Simulados (Automatizados com `pytest -v`):**
  - `test_configuracao_ausente`: Valida erro controlado quando `DEVEL_API_KEY` está vazia. (**PASSED**)
  - `test_entrada_vazia_dispara_erro`: Valida rejeição de entrada vazia. (**PASSED**)
  - `test_construcao_prompt_sucesso`: Confirma estrutura `system` + `user`. (**PASSED**)
  - `test_chamada_llm_sucesso`: Simula retorno válido do LLM. (**PASSED**)
  - `test_chamada_llm_servidor_indisponivel`: Simula `APIConnectionError` e valida mensagem amigável. (**PASSED**)
- **Testes Reais (Manuais):**
  - Execução de `python main.py` com acesso ao servidor da Devel e verificação de comportamento seguro quando o serviço está indisponível.

## 4. Declaração de Uso de Inteligência Artificial
Durante o desenvolvimento deste projeto, foram utilizadas ferramentas de IA (Gemini) como apoio didático para:
- Estruturar a separação de módulos e exceções personalizadas em Python;
- Corrigir erros de sintaxe no terminal Linux e configuração de mocks no `pytest`;
- Revisar comandos Git (branch, Pull Request, tags e remoção do `.env` do rastreamento) e estruturar a documentação final.

Todo o código, comandos e testes foram executados, verificados e validados localmente no ambiente Linux Mint.
EOF
