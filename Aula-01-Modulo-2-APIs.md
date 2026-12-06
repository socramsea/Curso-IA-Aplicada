# Módulo 2 — Aula 1: APIs, na prática
## Jornada de Engenharia de IA Aplicada — Do prompt à produção

**Tempo:** cerca de 60 minutos, com prática

## 1. O que é uma API, em uma frase
Uma API é um jeito de um programa pedir uma coisa para outro programa, e receber a resposta de volta, sem precisar saber como o outro funciona por dentro.

Exemplo: você pede para o modelo "resuma este texto". Você não precisa saber como ele foi treinado. Você só manda o texto, e recebe o resumo.

## 2. O que você manda, o que você recebe
Toda chamada tem 3 partes:

1. **O que você quer:** o prompt, o texto, a pergunta.
2. **Como você quer:** o modelo, a temperatura, o tamanho máximo da resposta.
3. **O que veio de volta:** a resposta, quantos tokens gastou, quanto tempo demorou.

Anote sempre as 3. Sem anotar, você não consegue repetir, nem medir custo, nem corrigir erro.

## 3. Prática — sua primeira chamada
Faça 3 chamadas, com o mesmo prompt, mudando só a temperatura:

Prompt: "Explique o que é um token, em 3 frases, para quem nunca ouviu falar de IA."

- Temperatura 0 — resposta mais direta, mais repetível.
- Temperatura 0.7 — resposta mais variada.
- Temperatura 1.2 — resposta mais criativa, e mais arriscada.

Anote, para cada uma:
| Temperatura | Resposta certa? | Tokens | Tempo | Observação |
|---|---|---|---|---|
| 0 | | | | |
| 0.7 | | | | |
| 1.2 | | | | |

## 4. O que decidir no final
1. Qual temperatura você usaria para responder uma pergunta técnica, que não pode errar?
2. Qual você usaria para criar uma ideia nova?
3. Por que temperatura alta pode inventar coisa?

## 5. Exercício para ensinar depois
Explique, em no máximo 5 frases:
1. O que é uma API?
2. O que você manda numa chamada?
3. O que você recebe de volta?
4. O que é temperatura?
5. Quando usar temperatura baixa?

## 6. Checklist
- [ ] Fiz as 3 chamadas, com o mesmo prompt
- [ ] Preenchi a tabela
- [ ] Escrevi as 3 decisões
- [ ] Escrevi a explicação em 5 frases
- [ ] Anotei em `02-APIs-e-Prompt-Engineering.md`

Próximo: Aula 2 — Prompt Engineering, com sistema de tarefas, tools e log.
