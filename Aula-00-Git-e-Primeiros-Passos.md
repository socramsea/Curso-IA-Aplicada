# Aula 0 — Git e os primeiros passos
## Pegando na mão, do zero, passo a passo
## Jornada de IA Aplicada — Do prompt à produção

**Para quem é:** para quem nunca usou Git, nunca clonou um repositório, e quer aprender de verdade.
**Tempo:** 30 minutos, fazendo junto.
**Você vai precisar:** computador com internet, VS Code instalado, e uma conta no GitHub.

---

## Passo 1 — O que é Git, em uma frase
Git é um jeito de guardar o histórico do seu trabalho, e de baixar e subir arquivos de um lugar comum, o GitHub, sem perder nada.

Pense assim: o GitHub é a pasta na nuvem. O Git é o programa que leva e traz os arquivos dessa pasta para o seu computador.

## Passo 2 — Criar sua conta no GitHub
1. Abra o navegador.
2. Vá para github.com
3. Clique em "Sign up" / "Cadastrar".
4. Coloque seu e-mail, crie uma senha, escolha um nome de usuário.
5. Confirme o e-mail que o GitHub mandar.

Pronto. Você tem uma conta.

## Passo 3 — Baixar o repositório da jornada
1. Abra o terminal no seu computador.
   - No Linux / Pop!_OS: aperte Ctrl + Alt + T.
2. Vá para a pasta Downloads:
```
cd ~/Downloads
```
3. Baixe o repositório:
```
git clone https://github.com/socramsea/Curso-IA-Aplicada.git
```
O que vai aparecer: "Cloning into 'Curso-IA-Aplicada'..." e depois "done". Isso quer dizer que deu certo.

4. Entre na pasta:
```
cd Curso-IA-Aplicada
```
5. Veja os arquivos:
```
ls
```
Você vai ver: `INDICE-DIDATICO.md`, `Aula-01-Transformers.md`, `01-Fundamentos.md`, e os outros.

## Passo 4 — Abrir no VS Code
1. No terminal, dentro da pasta, digite:
```
code .
```
O VS Code vai abrir, com a pasta do lado esquerdo.

2. Clique no arquivo `INDICE-DIDATICO.md`.
Ele é o mapa. Leia ele primeiro.

3. Depois clique no arquivo `Aula-01-Transformers.md`.
Essa é a Aula 1.

## Passo 5 — Fazer a Aula 1, devagar
1. Leia a Aula 1, uma parte de cada vez.
2. Faça a prática que ela pede, no terminal, copiando o comando que está lá.
3. Anote o que você aprendeu, no próprio arquivo, na parte de "Anotações".
4. Não pule. Se travar, volta um passo.

## Passo 6 — Atualizar o repositório, quando tiver coisa nova
Quando eu, ou outra pessoa, subir coisa nova no GitHub, você faz:
```
git pull
```
Isso traz tudo que é novo para o seu computador. Não apaga o que você fez, só atualiza.

## Passo 7 — Subir o que você fez
Quando você terminar um projeto, ou anotar alguma coisa, você sobe assim:
```
git add .
git commit -m "Fiz a Aula 1 do Módulo 1"
git push
```
- `git add .` = "pega tudo que eu mudei".
- `git commit -m "..."` = "guarda com essa mensagem".
- `git push` = "manda para o GitHub".

Se der erro no `push`, é porque você ainda não tem permissão nesse repositório, ou precisa fazer login. Não é que você errou o comando. Me manda o erro que a gente resolve juntos.

## O que fazer se der erro
- **"fatal: not a git repository":** você não está dentro da pasta do repositório. Digite `cd ~/Downloads/Curso-IA-Aplicada` e tente de novo.
- **"command not found: git":** o Git não está instalado. Instale com `sudo apt install git`.
- **"Permission denied":** você precisa de login no GitHub. Faça login no navegador primeiro, e tente de novo.

## Para onde eu vou, depois da Aula 0?
1. Aula 0 — esta, Git e primeiros passos.
2. Aula 1 — Transformers, tokens, contexto, temperatura.
3. Aula 2 — Comparativo de 4 modelos, projeto do Módulo 1.
4. Marcar o Dashboard e o Registro Semanal.
5. Módulo 2 — APIs.

Um passo de cada vez. Não pula. Pegando na mão, de verdade.
