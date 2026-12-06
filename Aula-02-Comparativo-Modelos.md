# Módulo 1 — Aula 2: Comparativo entre modelos, custo x qualidade
## Jornada de Engenharia de IA Aplicada — Do prompt à produção

**Status:** aula pronta para usar
**Pré-requisito:** Aula 1 — Transformers, tokens, contexto, temperatura
**Tempo:** cerca de 60 a 90 minutos, com prática

---

## 1. O que você vai sair sabendo fazer

Depois desta aula, você consegue:

- explicar a diferença entre modelo fechado e modelo aberto/local;
- comparar 4 modelos numa tarefa real, com os mesmos critérios;
- calcular custo por tarefa e latência, sem chute;
- escolher o modelo certo para cada caso — barato para o simples, forte para o difícil.

## 2. Fechado x aberto/local — em uma frase

- **Fechado:** você usa pela API, não vê o peso, paga por token, e depende do provedor. Geralmente é o mais forte e o mais fácil de começar.
- **Aberto/local:** você baixa o peso, roda no seu computador ou servidor, controla os dados, e paga pela máquina, não por token. Geralmente é mais barato em volume e mais privado — mas exige mais trabalho.

Nenhum dos dois é “o melhor” sempre. O melhor depende da tarefa, do custo e da privacidade.

## 3. Os 4 critérios que sempre usamos

Compare sempre com os mesmos critérios, senão a comparação não vale nada:

1. **Qualidade:** a resposta está certa? Está completa? Cita a fonte, quando precisa?
2. **Custo:** quanto custa por 1.000 tarefas? Conte tokens de entrada e de saída.
3. **Latência:** quanto tempo demora para responder? Meça, não adivinhe.
4. **Limitação:** o que ele não faz bem? Alucina em quê? Corta contexto quando?

Anote tudo numa tabela. Sem tabela, é opinião. Com tabela, é engenharia.

## 4. Prática — o projeto do Módulo 1

Escolha 4 modelos diferentes — por exemplo, 2 fechados e 2 abertos/locais. Use os mesmos 3 testes para todos:

**Teste A — programação:** "Escreva uma função em Python que lê um arquivo CSV de clientes e retorna os 10 que não renovaram nos últimos 90 dias, com o motivo, se houver."

**Teste B — raciocínio:** "O mecânico consertou o carro porque ele estava quebrado. Quem estava quebrado? Explique o raciocínio, em 3 frases."

**Teste C — resumo com fonte:** "Resuma este texto em 5 linhas, sem inventar nada que não esteja no texto, e diga o que não dá para afirmar com o texto."

Para cada modelo e cada teste, anote:

| Modelo | Teste | Certo? | Tokens in/out | Tempo | Custo estimado | Observação |
|---|---|---|---|---|---|---|
| Modelo 1 | A | | | | | |
| Modelo 1 | B | | | | | |
| Modelo 1 | C | | | | | |
| Modelo 2 | A | | | | | |
| ... | | | | | | |

### Como calcular o custo

Custo = (tokens de entrada × preço por 1.000 tokens de entrada) + (tokens de saída × preço por 1.000 tokens de saída)

Se o modelo é local, o custo é o custo da máquina por hora, dividido pelo número de tarefas por hora. Anote os dois, separado, para não misturar.

## 5. O que decidir no final

Depois da tabela, responda, por escrito:

1. Qual modelo ganhou em qualidade? Por quê?
2. Qual ganhou em custo? Por quê?
3. Qual você usaria para uma tarefa simples e repetida? Por quê?
4. Qual você usaria para uma tarefa difícil, que não pode errar? Por quê?
5. Quando você usaria um modelo aberto/local, mesmo ele sendo mais fraco?

Se você não consegue responder com os números da tabela, volte e refaça o teste. A decisão tem que sair da tabela, não da memória.

## 6. Exercício para ensinar depois

Explique, em no máximo 5 frases:

1. O que é um modelo fechado?
2. O que é um modelo aberto/local?
3. Por que comparar com os mesmos testes?
4. Por que custo por tarefa importa mais do que preço por token?
5. Quando o modelo mais barato é o certo?

## 7. Checklist desta aula

- [ ] Escolhi 4 modelos diferentes
- [ ] Rodei os mesmos 3 testes em todos
- [ ] Preenchi a tabela com qualidade, tokens, tempo e custo
- [ ] Escrevi as 5 decisões, com base na tabela
- [ ] Escrevi a explicação em 5 frases
- [ ] Anotei o resultado em `01-Fundamentos.md`

## 8. O que vem depois

Com a Aula 1 e a Aula 2, o Módulo 1 está completo para o projeto: o comparativo técnico entre 4 modelos, com análise de custo x qualidade.

Próximo passo: atualizar o `Dashboard.md` — Módulo 1 concluído, 1/8 — e o `Registro-Semanal.md`, com o que você aprendeu, onde travou e qual é a meta da próxima semana. Depois, Módulo 2 — APIs e Prompt Engineering.

---

*Este arquivo é a Aula 2 do Módulo 1. Para usar no repositório, salve como `01-Fundamentos-Aula-02-Comparativo-Modelos.md`, ou incorpore o conteúdo em `01-Fundamentos.md`.*
