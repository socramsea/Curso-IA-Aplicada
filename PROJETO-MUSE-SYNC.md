# Projeto — Muse Sync
## Jornada de IA Aplicada — Do prompt à produção

## O problema
A IA cria os arquivos, mas não consegue subir direto para o GitHub nem ver o computador da pessoa. Quem usa tem que baixar, copiar, dar commit e push na mão, toda vez.

## A solução
Um programa pequeno, que roda na máquina da pessoa, no VS Code / terminal, e faz esse trabalho:
1. Pega os arquivos baixados do Muse
2. Copia para o repositório
3. Dá commit
4. Dá push

## Versão 1 — já pronta
`muse-sync.py` — Python, sem instalar nada além do Python e do Git.
Uso:
```bash
python3 muse-sync.py --origem ~/Downloads/muse --mensagem "Adiciona Aula 1 e 2"
```

## Versão 2 — próxima
- Pedir a pasta e a mensagem, sem precisar digitar o comando todo
- Ignorar arquivos que não devem subir (.gitignore, vídeos, senhas)
- Mostrar o que vai subir antes de subir, e pedir confirmação

## Versão 3 — depois
- Sincronizar sozinho, quando chega arquivo novo
- Virar extensão do VS Code, com um botão "Sincronizar com o Muse"
- Depois, virar um agente: ele observa, sincroniza e avisa quando terminou

## Passo a passo no Git
1. Criar a pasta `projetos/muse-sync/` no repositório
2. Colocar o `muse-sync.py` lá, com um README simples
3. Testar na máquina do Marcos, com os arquivos da Aula 1 e 2
4. Anotar o que deu errado, corrigir, testar de novo
5. Escrever o que aprendeu, e ensinar de volta em 5 frases

## Como saber se funcionou
- Rodou sem erro no Pop!_OS
- Subiu os arquivos para o GitHub
- O `git pull` no outro computador trouxe os arquivos
- Outra pessoa consegue usar só lendo o README

## Regra
Nunca subir senha, token ou chave. O programa só copia arquivo, não pede senha em texto, não guarda nada secreto.
