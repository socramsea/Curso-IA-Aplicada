# Projeto MCP — nosso próprio MCP Server
## Jornada de IA Aplicada — Módulo 3
## Para amadurecer a ideia, passo a passo

## O que é MCP, em uma frase
MCP é um jeito padrão de dar ferramentas para um modelo de IA usar. O modelo pergunta, o servidor responde com a ferramenta certa, e o modelo usa o resultado para responder.

## O que a gente vai construir
Um MCP Server, em Python, que dá 4 ferramentas para o agente usar:

1. **ler_arquivo** — lê um arquivo da jornada, dentro de uma pasta permitida.
2. **buscar_manual** — busca uma informação no manual do mecânico, e devolve com a fonte.
3. **contar_tokens** — conta quantos tokens um texto usa, em português e em inglês.
4. **ver_dashboard** — lê o Dashboard e o Registro Semanal, e diz onde o aluno está.

## Como quem chega vai conectar — ou não
**Primeiro, local, sem conectar em nada:**
- Roda o servidor no terminal, com `python3 mcp-server.py`.
- Testa com o MCP Inspector, que é uma página que mostra as tools e deixa chamar elas na mão.
- Ninguém precisa conectar nada para aprender. Aprende primeiro, conecta depois.

**Depois, conectar, se quiser:**
- No Claude Desktop, no Cursor, ou no Muse, adiciona o servidor no arquivo de configuração, com o caminho do `mcp-server.py`.
- O cliente conecta, lista as tools, e o modelo passa a usar elas.
- Se der erro, volta para o Inspector e testa de novo. Não pula etapa.

## Segurança, desde o começo
- Só lê arquivos dentro da pasta da jornada. Nada fora dela.
- Só leitura, no começo. Escrita só depois, com permissão explícita.
- Nenhum segredo, nenhuma chave, nenhum comando livre.

## Passos do projeto
1. Server mínimo, com uma tool só: `contar_tokens`.
2. Testar no Inspector.
3. Adicionar `ler_arquivo` e `ver_dashboard`.
4. Adicionar `buscar_manual`, com fonte.
5. Conectar no Claude / Cursor / Muse.
6. Escrever o README do projeto, em português e em inglês, com como instalar, como testar e como conectar.

## O que o aluno sai sabendo fazer
- Explicar o que é Host, Client e Server no MCP.
- Criar um MCP Server do zero.
- Testar com o Inspector.
- Conectar em um cliente real, e usar as tools com um agente.
