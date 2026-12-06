# Jornada de IA Aplicada — Do prompt à produção
## Applied AI Engineering Journey — From prompt to production

![Do prompt à produção — Jornada de IA Aplicada, 8 módulos, 1 projeto por módulo](assets/banner.webp)

*Do prompt à produção — 8 módulos, 1 projeto por módulo. / From prompt to production — 8 modules, 1 project per module.*

> **Português:** Todo mundo ensina a usar IA. Aqui, a gente coloca IA em produção.
> **English:** Everyone teaches how to use AI. Here, we put AI into production.

Curso aberto, em português, com aulas em inglês e legenda em português e em inglês. 8 módulos, 1 projeto por módulo, tudo passo a passo, na sua máquina.

Open course, in Portuguese, with lessons in English and subtitles in Portuguese and English. 8 modules, 1 project per module, all step by step, on your machine.

---

## Como começar / How to start

```bash
git clone https://github.com/socramsea/Curso-IA-Aplicada.git
cd Curso-IA-Aplicada
```

1. Leia o `INDICE-DIDATICO.md` / Read `INDICE-DIDATICO.md`
2. Faça a `Aula-00-Git-e-Primeiros-Passos.md` / Do `Aula-00-Git-e-Primeiros-Passos.md`
3. Faça a `Aula-01-Transformers.md` / Do `Aula-01-Transformers.md`

## Módulos / Modules

| # | Módulo / Module | Projeto / Project |
|---|---|---|
| 1 | Fundamentos de IA e LLMs / AI and LLM Fundamentals | Comparativo de 4 modelos / Compare 4 models |
| 2 | APIs + Prompt Engineering | Sistema de tarefas com tools e log / Task system with tools and logs |
| 3 | MCP | MCP Server completo / Complete MCP Server |
| 4 | Agentes Autônomos / Autonomous Agents | Agente de engenharia de software / Software engineering agent |
| 5 | Arquitetura de Sistemas com IA / AI Systems Architecture | Arquitetura de um produto real / Architecture of a real product |
| 6 | RAG e Fine-Tuning | Sistema RAG de alta qualidade / High-quality RAG system |
| 7 | Segurança e Governança / Security and Governance | Camadas de segurança em um agente / Security layers in an agent |
| 8 | Capstone | Sistema completo publicado / Complete system, published |

## Baixar as aulas / Download the lessons

```bash
yt-dlp -a recursos/modulo1-links.txt \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --write-subs --write-auto-subs --sub-langs "pt,en" \
  -o "aulas/modulo1/%(title)s.%(ext)s"
mpv aulas/modulo1/*.webm
```

Legenda em português e em inglês, juntas. Os termos são em inglês, e é importante aprender inglês.
Subtitles in Portuguese and English, together. The terms are in English, and learning English matters.

Se a legenda der erro 429, espere 15 a 30 minutos e rode de novo. O yt-dlp pula o que já baixou.
If subtitles fail with error 429, wait 15 to 30 minutes and run again. yt-dlp skips what is already downloaded.

## Como contribuir / How to contribute

Veja o `CONTRIBUTING.md`. Você pode contribuir com código, com aula, com correção, ou com tradução.
See `CONTRIBUTING.md`. You can contribute with code, lessons, fixes, or translations.

## Licença / License

MIT — veja o `LICENSE`. / MIT — see `LICENSE`.

## Do prompt à produção / From prompt to production
