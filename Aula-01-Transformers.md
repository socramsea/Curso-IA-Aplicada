# Módulo 1 — Aula 1: Transformers, na prática
## Curso: Engenharia de IA Aplicada — Do prompt à produção

**Status:** aula pronta para usar
**Pré-requisito:** nenhum, só saber programar o básico
**Tempo:** cerca de 60 a 90 minutos, com prática

---

## 1. O que você vai sair sabendo fazer

Depois desta aula, você consegue explicar, com suas palavras:

- o que é um Transformer e por que ele mudou a IA;
- o que é atenção, token e janela de contexto;
- por que o mesmo texto custa mais em português do que em inglês;
- quando um modelo vai alucinar, e o que fazer para reduzir isso.

E você vai ter feito, na prática, a comparação de tokens em português e inglês.

---

## 2. Antes do Transformer, como era?

Antes, o modelo lia palavra por palavra, em sequência, como quem lê um livro sem poder voltar atrás. Ele esquecia o começo da frase quando chegava no fim.

Isso era lento e perdia contexto.

O Transformer, apresentado no paper “Attention Is All You Need” (2017), mudou isso: ele olha o texto inteiro de uma vez.

## 3. Atenção — a ideia central, em uma frase

**Atenção é: para cada palavra, decidir quais outras palavras importam mais para entender ela.**

Exemplo, em português:

> “O mecânico consertou o carro porque ele estava quebrado.”

Para entender “ele”, o modelo precisa dar mais atenção a “carro” do que a “mecânico”.

Se ele der atenção ao lugar errado, ele entende errado — e responde errado. É daí que nasce boa parte das alucinações.

### Como ensinar isso para outra pessoa

Use a analogia do manual: quando você lê um manual de reparo, você não lê tudo com a mesma atenção. Você destaca a parte que importa para o problema da vez. Atenção é esse destaque, feito automaticamente, para cada palavra.

## 4. Tokens — o texto é quebrado em pedaços

O modelo não lê palavras. Ele lê **tokens**, que são pedaços de texto.

Exemplo:
- “Engenharia” pode virar 1, 2 ou 3 tokens, dependendo do modelo.
- “IA” pode ser 1 token.
- Uma frase longa em português geralmente vira mais tokens do que a mesma frase em inglês.

Por que isso importa?
1. **Custo:** você paga por token, na entrada e na saída.
2. **Janela de contexto:** a janela é medida em tokens, não em palavras.
3. **Velocidade:** mais tokens, mais tempo.

## 5. Janela de contexto, temperatura e top-p

- **Janela de contexto:** quanto texto o modelo consegue “lembrar” de uma vez. Se passar disso, ele corta o começo.
- **Temperatura:** controla o quanto a resposta varia. Baixa = mais previsível e repetível. Alta = mais criativa e mais arriscada.
- **Top-p:** controla o conjunto de palavras candidatas a cada passo. Valores menores = mais conservador.

Regra prática para o curso:
- Para código, resposta técnica e com fonte: temperatura baixa.
- Para brainstorm e ideias: temperatura mais alta, depois valide.

## 6. Prática — compare tokens em português e inglês

Use o material que já está no repositório, em `recursos/modulo1.md`:

```bash
python3 -m venv .venv && source .venv/bin/activate
pip install tiktoken
```

Depois, rode este script e anote o resultado:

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
```

### O que anotar

- Quantos tokens cada frase usou?
- Qual idioma usou mais tokens? Por quê?
- O que isso muda no custo, se você mandar esse texto 1.000 vezes para uma API?

Escreva as respostas em **Anotações** no arquivo `01-Fundamentos.md`.

## 7. Vídeos e leitura desta aula

Assista nesta ordem, com legenda em português quando houver — se não houver, use `"pt,en"` no `yt-dlp`, para não ficar sem legenda:

1. 3Blue1Brown — Transformers, the tech behind LLMs (cap. 5)
   https://www.youtube.com/watch?v=wjZofJX0v4M
2. 3Blue1Brown — Attention in transformers, step-by-step (cap. 6)
   https://www.youtube.com/watch?v=eMlx5fFNoYc
3. Andrej Karpathy — Let's build the GPT Tokenizer
   https://www.youtube.com/watch?v=zduSFxRajkE

Leitura:
- The Illustrated Transformer (Jay Alammar): https://jalammar.github.io/illustrated-transformer/

Para baixar com legenda em português:

```bash
yt-dlp -a recursos/modulo1-links.txt \
  -f "bv*[height<=720]+ba/b[height<=720]" \
  --write-subs --write-auto-subs --sub-langs "pt,en" \
  -o "aulas/modulo1/%(title)s.%(ext)s"
```

> Os vídeos são para estudo pessoal. A pasta `aulas/` está no `.gitignore`: não publique vídeos de terceiros.

## 8. Exercício para ensinar depois

Explique, em voz alta ou por escrito, em no máximo 5 frases:

1. O que é um Transformer?
2. O que é atenção?
3. O que é um token?
4. Por que português costuma custar mais?
5. O que você faria para um modelo não alucinar tanto numa resposta técnica?

Se você não consegue explicar em 5 frases, volte na seção 3 e 4. Ensinar é o teste de que você aprendeu de verdade.

## 9. Checklist desta aula

- [ ] Assisti aos dois vídeos do 3Blue1Brown
- [ ] Assisti ao vídeo do Karpathy sobre tokenizer
- [ ] Rodei o script com `tiktoken` e anotei os números
- [ ] Escrevi a explicação em 5 frases
- [ ] Anotei o que aprendi em `01-Fundamentos.md`

## 10. O que vem depois

Próxima aula do Módulo 1: comparativo entre modelos — fechado vs. aberto/local, custo x qualidade, latência — que é o projeto do módulo:

**Projeto do Módulo 1:** comparativo técnico entre 4 modelos diferentes em tarefas reais de programação e raciocínio, com análise de custo x qualidade.

---

*Este arquivo é a Aula 1 do Módulo 1. Para usar no repositório, salve como `01-Fundamentos-Aula-01-Transformers.md`, ou incorpore o conteúdo em `01-Fundamentos.md`.*
