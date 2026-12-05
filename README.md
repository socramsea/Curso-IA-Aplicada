# Curso: Engenharia de IA Aplicada

Curso pessoal, aberto e orientado a projetos. 8 módulos, cada um termina com um entregável real. Acompanhamento em Markdown (Obsidian ou GitHub).

## Como usar este repo

1. Clone e abra o `Dashboard.md`:
   ```bash
   git clone https://github.com/socramsea/Curso-IA-Aplicada.git
   cd Curso-IA-Aplicada
   ```
2. Siga os módulos em ordem: `01-Fundamentos.md` até `08-Capstone.md`.
3. Em cada módulo: marque o checklist, faça o projeto, anote o que aprendeu.
4. Registre a semana no `Registro-Semanal.md`.

## Baixar as aulas pelo terminal (sem anúncio)

Instale as ferramentas (Linux/Debian/Ubuntu/Pop!_OS):
```bash
sudo apt install mpv yt-dlp
```

Baixe todas as aulas do Módulo 1 de uma vez, com legenda em inglês:
```bash
yt-dlp -a recursos/modulo1-links.txt \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --write-subs --write-auto-subs --sub-langs "en" \
  -o "aulas/modulo1/%(title)s.%(ext)s"
```

Assista no player:
```bash
mpv aulas/modulo1/*.webm
```

Se o yt-dlp falhar, atualize: `pip install -U yt-dlp`.

> Os vídeos são para estudo pessoal. A pasta `aulas/` está no `.gitignore`: não publique vídeos de terceiros.

## Dica

Veja o material técnico em inglês, com legenda em inglês. Docs, papers e APIs estão quase sempre nesse idioma.

## Módulos

| # | Módulo | Projeto |
|---|--------|---------|
| 1 | Fundamentos de IA e LLMs | Comparativo de 4 modelos |
| 2 | APIs + Prompt Engineering | Sistema de tarefas com tools e log |
| 3 | MCP | MCP Server completo |
| 4 | Agentes Autônomos | Agente de engenharia de software |
| 5 | Arquitetura de Sistemas com IA | Arquitetura de um produto real |
| 6 | RAG e Fine-Tuning | Sistema RAG de alta qualidade |
| 7 | Segurança e Governança | Camadas de segurança em um agente |
| 8 | Capstone | Sistema completo publicado |
