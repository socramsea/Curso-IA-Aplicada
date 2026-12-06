# Guia do Curso: Engenharia de IA Aplicada
## Do prompt à produção

**Repositório:** https://github.com/socramsea/Curso-IA-Aplicada
**Instagram:** @socramdesea — Marcos Sea | Engenheiro de Software
**Versão do guia:** 05/12/2026 — baseada no repositório como ele estava nesse dia, com 8 módulos e 0% concluído

Curso pessoal, aberto e orientado a projetos. O objetivo é aprender e repassar o conhecimento. Se a pessoa quiser ajudar com os custos para manter a estrutura de pé, pode contribuir voluntariamente — sem valor fixo por enquanto.

---

## 1. Para quem é, e o que você sai sabendo fazer

Para quem já programa e quer sair do uso casual de IA para construir sistemas de IA que funcionam em produção.

Ao terminar, você terá passado por todo o caminho:

prompt → API → MCP → agente → arquitetura → RAG / fine-tuning → segurança → capstone publicado

Cada módulo termina com um entregável real, não só com teoria.

## 2. Como começar em 10 minutos

1. Clone o repositório e abra o `Dashboard.md`:
   ```bash
   git clone https://github.com/socramsea/Curso-IA-Aplicada.git
   cd Curso-IA-Aplicada
   ```
2. Siga os módulos em ordem, do `01-Fundamentos.md` ao `08-Capstone.md`.
3. Em cada módulo:
   - marque o checklist,
   - faça o projeto,
   - anote o que aprendeu em **Anotações** e em **Recursos usados**.
4. No fim da semana, registre tudo no `Registro-Semanal.md`:
   o que fez, principais aprendizados, bloqueios e a meta da próxima semana.
5. Acompanhe o progresso no `Dashboard.md`. O módulo atual, em 05/12/2026, é o 01 — Fundamentos, com a próxima ação: estudar Transformers, visão prática.

Dá para acompanhar em Markdown no GitHub ou no Obsidian.

## 3. O que você precisa instalar

No Linux / Debian / Ubuntu / Pop!_OS, para baixar e assistir às aulas pelo terminal, sem anúncio:

```bash
sudo apt install mpv yt-dlp
```

Para a prática do Módulo 1:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install tiktoken
```

Compare quantos tokens o mesmo texto usa em português e em inglês.

Se o `yt-dlp` falhar, atualize:

```bash
pip install -U yt-dlp
```

## 4. Como baixar as aulas

As aulas do Módulo 1 estão listadas em `recursos/modulo1-links.txt`:

```bash
yt-dlp -a recursos/modulo1-links.txt \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --write-subs --write-auto-subs --sub-langs "en" \
  -o "aulas/modulo1/%(title)s.%(ext)s"
```

Para assistir:

```bash
mpv aulas/modulo1/*.webm
```

> Os vídeos são para estudo pessoal. A pasta `aulas/` está no `.gitignore` — não publique vídeos de terceiros.

Dica do curso: veja o material técnico em inglês, com legenda em inglês. Docs, papers e APIs estão quase sempre nesse idioma.

### Recursos do Módulo 1

Vídeos:
1. 3Blue1Brown — Transformers, the tech behind LLMs (cap. 5)
2. 3Blue1Brown — Attention in transformers, step-by-step (cap. 6)
3. Andrej Karpathy — Let's build the GPT Tokenizer

Leitura:
- The Illustrated Transformer (Jay Alammar): https://jalammar.github.io/illustrated-transformer/

## 5. O mapa dos 8 módulos

### Módulo 1 — Fundamentos de IA e LLMs para Programadores
**Objetivo:** entender de verdade como os modelos de linguagem funcionam e seus trade-offs práticos.
**Dominar ao terminar:** tokens, contexto, temperatura, top-p e sampling; diferenças práticas entre os principais modelos; limitações reais dos LLMs; quando usar modelo fechado vs. aberto/local; noções de custo e latência.
**Checklist:** Transformers (visão prática), tokenização, janela de contexto, parâmetros de geração, comparativo entre modelos atuais, modelos locais (Ollama, LM Studio, vLLM), limitações e alucinações.
**Projeto:** comparativo técnico entre 4 modelos diferentes em tarefas reais de programação e raciocínio, com análise de custo x qualidade.

### Módulo 2 — APIs de IA Generativa + Prompt Engineering Avançado
**Objetivo:** falar fluentemente com os modelos via código.
**Dominar ao terminar:** uso profissional das principais APIs (OpenAI, Anthropic, Google, Groq); Structured Outputs / JSON Mode; Function Calling / Tool Calling; técnicas avançadas de prompt; versionamento e avaliação de prompts; erros, retry e fallback.
**Checklist:** autenticação, chamadas básicas e streaming; Structured Outputs com schema (Pydantic/Zod); Tool Calling; ReAct, Chain-of-Thought, Few-shot; Meta-prompting e Self-consistency; versionar prompts com arquivos + git; avaliar prompts com conjunto de testes; retry com backoff, timeouts e fallback entre provedores.
**Projeto:** sistema que recebe uma tarefa técnica, quebra em etapas, chama ferramentas e devolve resposta estruturada + log de raciocínio.

### Módulo 3 — MCP (Model Context Protocol)
**Objetivo:** dominar a camada padrão de integração entre LLMs e o mundo externo.
**Dominar ao terminar:** arquitetura Host → Client → Server; diferença entre Tools, Resources e Prompts; criação de MCP Servers (Python e/ou TypeScript); exposição de ferramentas reais (banco, filesystem, APIs, Git); boas práticas de segurança no MCP; integração com Claude, Cursor e outros clients.
**Checklist:** especificação e ciclo de vida do protocolo; transportes stdio e HTTP; server mínimo com uma tool; Resources e Prompts; tool de filesystem com escopo restrito; tool de banco de dados (somente leitura primeiro); tool de execução de comandos controlada (allowlist); tool de API externa; testar com MCP Inspector; conectar ao Claude e ao Cursor.
**Projeto:** MCP Server completo que permita a um agente ler e escrever arquivos, consultar um banco de dados, executar comandos controlados e buscar informações em uma API externa.

### Módulo 4 — Criação de Agentes Autônomos
**Objetivo:** construir agentes que realmente executam trabalho sozinhos.
**Dominar ao terminar:** diferença entre chatbot, workflow e agente; padrões ReAct, Plan-and-Execute, Multi-Agent; frameworks relevantes (LangGraph, CrewAI, smolagents, OpenAI Agents); memória de curto e longo prazo; controle de loop, parada e recuperação de erro; observabilidade de agentes.
**Checklist:** loop de agente do zero, sem framework; ReAct e Plan-and-Execute na prática; LangGraph (grafos de estado); um segundo framework para comparar; memória de curto e longo prazo; limites de passos, orçamento e critérios de parada; recuperação de erro e replanejamento; tracing (Langfuse, LangSmith ou similar).
**Projeto:** agente de Engenharia de Software que recebe uma demanda, planeja, escreve código, testa, corrige e abre um Pull Request (ou simula).

### Módulo 5 — Arquitetura de Sistemas com IA
**Objetivo:** saber desenhar sistemas que funcionam em produção, não só demos.
**Dominar ao terminar:** padrões de arquitetura com LLMs (RAG, Agentic, Hybrid); roteamento de modelos; cache semântico e redução de custo; latência e fallback; avaliação contínua; trade-offs custo × qualidade × velocidade × complexidade.
**Checklist:** padrões RAG, agentic e híbrido; roteador de modelos (barato para simples, forte para difícil); prompt caching e cache semântico; streaming, filas e processamento assíncrono; fallback entre modelos e provedores; evals contínuos (golden set + regressão); métricas — custo por requisição, p95 de latência, taxa de sucesso; documentar decisões (ADRs).
**Projeto:** desenhar + implementar a arquitetura completa de um produto real (ex.: assistente interno de empresa ou agente de suporte técnico avançado).

### Módulo 6 — Processamento de Dados, RAG e Fine-Tuning
**Objetivo:** saber quando e como melhorar o conhecimento do sistema.
**Dominar ao terminar:** RAG clássico vs. avançado (Hybrid, Agentic, GraphRAG); chunking e qualidade de retrieval; avaliação de RAG; quando fazer Fine-Tuning (e quando não); LoRA / QLoRA na prática; preparação de dataset de qualidade.
**Checklist:** embeddings e bancos vetoriais; pipeline de ingestão, chunking, indexação e retrieval; estratégias de chunking e metadados; busca híbrida (BM25 + vetorial) e reranking; Agentic RAG e noções de GraphRAG; métricas de RAG (relevância do contexto, fidelidade, correção da resposta); decisão prompt vs. RAG vs. fine-tuning; LoRA / QLoRA em modelo pequeno; curadoria e limpeza de dataset.
**Projeto:** construir um sistema RAG de alta qualidade + opcionalmente um fine-tuning leve em um modelo menor para uma tarefa específica.

### Módulo 7 — Segurança e Governança em IA
**Objetivo:** construir sistemas que não explodem na mão do usuário nem da empresa.
**Dominar ao terminar:** principais vulnerabilidades (Prompt Injection, Data Leakage, Indirect Injection); guardrails práticos; logging, tracing e auditabilidade; controle de permissões em agentes e MCP; uso responsável e riscos legais básicos.
**Checklist:** OWASP Top 10 para LLMs; prompt injection direta e indireta (testar em seus próprios agentes); vazamento de dados e segredos; guardrails de entrada e saída; mínimo privilégio em tools e MCP; confirmação humana para ações sensíveis; logs e trilha de auditoria; noções de LGPD e riscos legais.
**Projeto:** aplicar camadas de segurança e observabilidade em um dos agentes criados anteriormente.

### Módulo 8 — Projeto Integrador (Capstone)
**Objetivo:** juntar tudo em um sistema completo e publicado.

Requisitos mínimos:
- [ ] Uso de Agentes
- [ ] Uso de MCP
- [ ] Alguma forma de RAG ou memória
- [ ] Avaliação de qualidade
- [ ] Preocupação com custo
- [ ] Camada de segurança
- [ ] Documentação clara
- [ ] Repositório público (GitHub)

Quebra do projeto:
1. Definição do problema e escopo
2. Arquitetura
3. Implementação dos agentes
4. Integração via MCP
5. RAG / Memória
6. Segurança e guardrails
7. Avaliação
8. Documentação e README
9. Deploy / demonstração

Preencha no arquivo do módulo: ideia do projeto, links do repositório, da demo e da documentação.

## 6. Rotina semanal sugerida

- **Segunda:** escolha o tópico da semana no módulo atual e baixe o material.
- **Durante a semana:** estude, marque o checklist e faça anotações no arquivo do módulo.
- **Antes de passar de módulo:** entregue o projeto do módulo e preencha **Link do projeto** e **Status do projeto**.
- **Fim de semana:** preencha o `Registro-Semanal.md` e atualize o `Dashboard.md` — progresso, módulo atual e próxima ação.

Não pule o projeto para avançar mais rápido. No fim, é o projeto que prova o que você aprendeu.

## 7. Estrutura do repositório

```
01-Fundamentos.md
02-APIs-e-Prompt-Engineering.md
03-MCP.md
04-Agentes-Autonomos.md
05-Arquitetura-de-Sistemas.md
06-RAG-e-Fine-Tuning.md
07-Seguranca-e-Governanca.md
08-Capstone.md
Dashboard.md
Registro-Semanal.md
README.md
LEIAME.md
recursos/
  modulo1-links.txt
  modulo1.md
```

## 8. Apoio e contribuição

Curso aberto, mantido por ajuda de custo voluntária. Se o conteúdo te ajudou e você quiser ajudar a manter a estrutura de pé, contribua voluntariamente — sem valor fixo por enquanto. Não é um preço.

Para sugerir uma correção, um recurso ou um projeto, abra uma issue ou um pull request no repositório, explicando o que muda e por quê.
