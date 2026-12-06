# Módulo 1 — Aula 1: Transformers, na prática
## Jornada de IA Aplicada — Do prompt à produção
## Bem explicativo, passo a passo, pegando na mão

**Tempo:** 60 a 90 minutos, fazendo junto.
**Você vai precisar:** computador, VS Code, internet, e o repositório já clonado (Aula 0).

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
No VS Code, aperte Ctrl + ` (a tecla do acento, do lado do 1). Vai abrir o terminal embaixo. Ou, no terminal do Linux, digite:
```
cd ~/Downloads/Curso-IA-Aplicada
```

### Passo 4.2 — Crie o ambiente e instale o tiktoken
Digite, uma linha de cada vez, e aperte Enter depois de cada uma:
```
python3 -m venv .venv
source .venv/bin/activate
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
```
python3 pratica-tokens.py
```

### Passo 4.5 — O que vai aparecer, e o que anotar
Vai aparecer, para cada frase, um número e uma lista. Exemplo do que você vai ver (os números podem mudar um pouco, dependendo da versão):
```
13 tokens: O mecânico consertou o carro porque ele estava quebrado.
[123, 456, ...]
11 tokens: The mechanic fixed the car because it was broken.
[123, 456, ...]
```

Anote, no caderno ou no arquivo `01-Fundamentos.md`, na parte de "Anotações":
1. Quantos tokens cada frase usou?
2. Qual idioma usou mais tokens? Português ou inglês?
3. O que isso muda no custo, se você mandar esse texto 1.000 vezes para uma API?

Resposta que você deve chegar: português usa mais tokens, então custa mais e ocupa mais da janela de contexto. Por isso, para o assistente de mecânicos, em português, o custo por pergunta é maior — e você precisa medir isso.

### Passo 4.6 — Se der erro
- **"ModuleNotFoundError: No module named 'tiktoken'":** você esqueceu de ativar o ambiente. Digite `source .venv/bin/activate` e depois `pip install tiktoken` de novo.
- **"python3: command not found":** instale o Python, e me avisa.
- **Nada aparece:** veja se você salvou o arquivo `pratica-tokens.py` antes de rodar. No VS Code, aperte Ctrl + S.

## 5. Vídeos desta aula
Assista nesta ordem, com legenda em português:
1. 3Blue1Brown — Transformers, the tech behind LLMs: https://www.youtube.com/watch?v=wjZofJX0v4M
2. 3Blue1Brown — Attention in transformers, step-by-step: https://www.youtube.com/watch?v=eMlx5fFNoYc
3. Andrej Karpathy — Let's build the GPT Tokenizer: https://www.youtube.com/watch?v=zduSFxRajkE

Leitura: The Illustrated Transformer: https://jalammar.github.io/illustrated-transformer/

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
