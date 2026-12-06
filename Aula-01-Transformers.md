# Módulo 1 — Aula 1: Transformers, na prática
## Jornada de IA Aplicada — Do prompt à produção
## Bem explicativo, passo a passo, pegando na mão

**Tempo:** 60 a 90 minutos, fazendo junto.
**Você vai precisar:** computador, VS Code, internet, e o repositório já clonado (Aula 0).

**Importante, para entender o que é esta aula:** os vídeos são em inglês, com legenda em português e em inglês, juntas. A aula, a explicação e a prática são em português, e você roda tudo direto na sua máquina, no seu terminal. Não precisa de Instagram, não precisa de anúncio, não precisa pagar nada para fazer esta aula. É você, o VS Code e o terminal.

**Sobre o inglês:** os termos são em inglês, e é importante aprender inglês. Transformer, attention, token, context window, temperature, top-p — esses nomes não se traduzem, se usam em inglês no trabalho, no código e na documentação. Por isso a legenda é em português e em inglês, juntas: você entende em português, e aprende o termo em inglês. Não fuja do inglês, aprenda ele fazendo.

**Sobre os nossos projetos:** os projetos que estão aqui são uma amostra, um exemplo. Eles servem para você ver como faz, e depois fazer o seu. Não copie e pare por aí. Aprenda com a amostra, e crie a sua versão, com o seu problema, com os seus dados.

## 0. Linux ou Windows — os comandos são quase iguais
Nesta aula, os comandos são dados para os dois sistemas. Use só o do seu sistema.

| O que fazer | Linux (Pop!_OS, Ubuntu) | Windows (Microsoft) |
|---|---|---|
| Entrar na pasta | `cd ~/Downloads/Curso-IA-Aplicada` | `cd C:\Users\SeuNome\Downloads\Curso-IA-Aplicada` |
| Criar o ambiente | `python3 -m venv .venv` | `python -m venv .venv` |
| Ativar o ambiente | `source .venv/bin/activate` | `.venv\Scripts\activate` |
| Instalar o tiktoken | `pip install tiktoken` | `pip install tiktoken` |
| Rodar a prática | `python3 pratica-tokens.py` | `python pratica-tokens.py` |

No Windows, o terminal é o PowerShell ou o Prompt de Comando, dentro do VS Code. No Linux, é o terminal do VS Code, ou o terminal do sistema, com Ctrl + Alt + T.

---

## 1. O que você vai sair sabendo fazer
Depois desta aula, você consegue explicar, com suas palavras:
- o que é um Transformer;
- o que é atenção, token e janela de contexto;
- por que o mesmo texto custa mais em português do que em inglês;
- quando um modelo vai alucinar, e o que fazer para reduzir isso.

E você vai ter feito, na prática, a comparação de tokens em português e inglês.

## 2. Atenção — a ideia central, em uma frase
**Atenção é: para cada palavra, decidir quais outras palavras importam mais para entender ela.**

Exemplo:
> "O mecânico consertou o carro porque ele estava quebrado."

Para entender "ele", o modelo precisa dar mais atenção a "carro" do que a "mecânico". Se ele der atenção ao lugar errado, ele entende errado — e responde errado.

## 3. Tokens — o texto é quebrado em pedaços
O modelo não lê palavras. Ele lê **tokens**, pedaços de texto.

Exemplo: "Engenharia" pode virar 2 ou 3 tokens. "IA" pode ser 1 token. Uma frase em português geralmente vira mais tokens do que a mesma frase em inglês.

Por que isso importa?
1. **Custo:** você paga por token.
2. **Janela de contexto:** a janela é medida em tokens, não em palavras.
3. **Velocidade:** mais tokens, mais tempo.

## 4. Prática — transformar texto em token, passo a passo

### Passo 4.1 — Abra o terminal, dentro da pasta do repositório
No VS Code, aperte Ctrl + ` (a tecla do acento, do lado do 1). Vai abrir o terminal embaixo.

- **Linux:** digite `cd ~/Downloads/Curso-IA-Aplicada`
- **Windows:** digite `cd C:\Users\SeuNome\Downloads\Curso-IA-Aplicada` — troque `SeuNome` pelo seu nome de usuário no Windows.

### Passo 4.2 — Crie o ambiente e instale o tiktoken
Digite, uma linha de cada vez, e aperte Enter depois de cada uma.

**Linux:**
```
python3 -m venv .venv
source .venv/bin/activate
pip install tiktoken
```

**Windows:**
```
python -m venv .venv
.venv\Scripts\activate
pip install tiktoken
```
O que vai aparecer: o terminal vai baixar o tiktoken e mostrar "Successfully installed tiktoken". Se aparecer "command not found: python3", instale o Python primeiro, e me avisa.

### Passo 4.3 — Crie o arquivo da prática
No VS Code, crie um arquivo novo chamado `pratica-tokens.py`, na pasta do repositório. Cole este código dentro dele, exatamente como está:
```python
import tiktoken

enc = tiktoken.get_encoding("cl100k_base")

textos = [
    "O mecânico consertou o carro porque ele estava quebrado.",
    "The mechanic fixed the car because it was broken.",
    "Compare quantos tokens o mesmo texto usa em português e em inglês.",
    "Compare how many tokens the same text uses in Portuguese and English.",
]

for texto in textos:
    tokens = enc.encode(texto)
    print(len(tokens), "tokens:", texto)
    print(tokens)
    print()
```

### Passo 4.4 — Rode o arquivo
No terminal, digite:
- **Linux:** `python3 pratica-tokens.py`
- **Windows:** `python pratica-tokens.py`

### Passo 4.5 — O que vai aparecer, e o que anotar
Vai aparecer, para cada frase, um número e uma lista. O resultado que você deve ver é este, que eu rodei e conferi:
```
16 tokens: O mecânico consertou o carro porque ele estava quebrado.
10 tokens: The mechanic fixed the car because it was broken.
17 tokens: Compare quantos tokens o mesmo texto usa em português e em inglês.
13 tokens: Compare how many tokens the same text uses in Portuguese and English.
```

Anote, no caderno ou no arquivo `01-Fundamentos.md`, na parte de "Anotações":
1. Quantos tokens cada frase usou?
2. Qual idioma usou mais tokens? Português ou inglês?
3. O que isso muda no custo, se você mandar esse texto 1.000 vezes para uma API?

Resposta que você deve chegar: português usa mais tokens, então custa mais e ocupa mais da janela de contexto. Por isso, para o assistente de mecânicos, em português, o custo por pergunta é maior — e você precisa medir isso.

### Passo 4.6 — Se der erro
- **"ModuleNotFoundError: No module named 'tiktoken'":** você esqueceu de ativar o ambiente. No Linux, digite `source .venv/bin/activate`. No Windows, digite `.venv\Scripts\activate`. Depois, `pip install tiktoken` de novo.
- **"python3: command not found" / "python: command not found":** o Python não está instalado, ou não está no PATH. No Windows, instale o Python em python.org e marque "Add Python to PATH". No Linux, instale com `sudo apt install python3 python3-venv`.
- **Nada aparece:** veja se você salvou o arquivo `pratica-tokens.py` antes de rodar. No VS Code, aperte Ctrl + S.

## 5. Vídeos desta aula
Assista nesta ordem, com legenda em português. Os títulos certos, conferidos no download:
1. 3Blue1Brown — Transformers, the tech behind LLMs (cap. 5): https://www.youtube.com/watch?v=wjZofJX0v4M
2. 3Blue1Brown — Attention in transformers, step-by-step (cap. 6): https://www.youtube.com/watch?v=eMlx5fFNoYc
3. Andrej Karpathy — Let's build the GPT Tokenizer: https://www.youtube.com/watch?v=zduSFxRajkE

Leitura: The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/

Para baixar com legenda em português:
```bash
yt-dlp -a recursos/modulo1-links.txt \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --write-subs --write-auto-subs --sub-langs "pt,en" \
  -o "aulas/modulo1/%(title)s.%(ext)s"
```

**Detalhes que já foram validados no download:**
- O formato que baixa é `.webm`, não `.mkv` nem `.mp4`. Assista com `mpv aulas/modulo1/*.webm`.
- Os 3 links estão certos, e os títulos acima são os títulos reais dos vídeos.
- Para assistir com a legenda em português, o mpv pode pegar a legenda em inglês primeiro. Force o português:
```
mpv --slang=pt --sid=auto "aulas/modulo1/Transformers, the tech behind LLMs ｜ Deep Learning Chapter 5.webm"
```
Enquanto o vídeo roda, aperte `v` para trocar entre as legendas: português, inglês, e sem legenda.
- Se a legenda der erro **429 (Too Many Requests)**, é o YouTube limitando pedidos. Espere 15 a 30 minutos e rode de novo, só a legenda:
```
yt-dlp "https://www.youtube.com/watch?v=wjZofJX0v4M" \
  --skip-download --write-subs --write-auto-subs --sub-langs "pt,en" \
  --sleep-subtitles 5 \
  -o "aulas/modulo1/%(title)s.%(ext)s"
```
O yt-dlp pula o que já baixou.
- Se aparecer o aviso de JavaScript runtime, instale o Node e configure:
```
sudo apt install nodejs
mkdir -p ~/.config/yt-dlp
echo "--js-runtimes node" >> ~/.config/yt-dlp/config
```
No Windows, instale o Node em nodejs.org.

## 6. Exercício para ensinar depois
Explique, em no máximo 5 frases:
1. O que é um Transformer?
2. O que é atenção?
3. O que é um token?
4. Por que português costuma custar mais?
5. O que você faria para um modelo não alucinar tanto numa resposta técnica?

## 7. Checklist desta aula
- [ ] Assisti aos dois vídeos do 3Blue1Brown
- [ ] Assisti ao vídeo do Karpathy
- [ ] Rodei o `pratica-tokens.py` e anotei os números
- [ ] Escrevi a explicação em 5 frases
- [ ] Anotei o que aprendi em `01-Fundamentos.md`

## 8. Como marcar o Dashboard e o Registro Semanal — passo a passo

### Dashboard.md — o que marcar
1. Abra o arquivo `Dashboard.md` no VS Code.
2. Na lista de progresso, marque o Módulo 1 como feito, trocando `[ ]` por `[x]`:
```
- [x] Módulo 1 - Fundamentos de IA e LLMs
```
3. Troque o progresso de `0/8` para `1/8`.
4. Troque o módulo atual de `01 - Fundamentos` para `02 - APIs + Prompt Engineering`.
5. Troque a próxima ação para: `estudar APIs, Aula 1`.
6. Salve o arquivo, Ctrl + S.

### Registro-Semanal.md — o que escrever
1. Abra o arquivo `Registro-Semanal.md`.
2. Escreva a semana, por exemplo: `Semana de 05/12 a 12/12`.
3. Em "O que eu fiz": escreva o que você fez nesta aula, por exemplo: "Fiz a Aula 1, rodei o tiktoken, comparei PT x EN".
4. Em "Principais aprendizados": escreva 3 coisas que você aprendeu.
5. Em "Bloqueios / Dificuldades": escreva onde você travou, se travou.
6. Em "Meta da próxima semana": escreva "Fazer a Aula 2, comparativo de 4 modelos".
7. Salve o arquivo, Ctrl + S.

### Depois de marcar, subir para o GitHub
No terminal, dentro da pasta do repositório:
```
git add .
git commit -m "Fiz a Aula 1 do Módulo 1, marquei Dashboard e Registro"
git push
```

## 9. O que vem depois
**Aula 2:** comparativo entre 4 modelos — fechado vs. aberto/local, custo x qualidade, latência. É o projeto do Módulo 1.
**Aula 3:** não existe Aula 3 no Módulo 1. Depois da Aula 2, o Módulo 1 está completo. Você marca o Dashboard, marca o Registro Semanal, e vai para o Módulo 2.
