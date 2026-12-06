#!/usr/bin/env python3
"""
muse-sync.py — Ferramenta para subir os arquivos do Muse para o GitHub,
rodando na sua máquina, no VS Code / terminal.

Por que ela existe:
- O Muse não consegue escrever direto no seu GitHub hoje.
- Você baixa os arquivos do Muse, e essa ferramenta faz o resto:
  copia para o repositório, dá commit e dá push.

Como usar, no terminal, dentro da pasta do repositório:
    python3 muse-sync.py --origem ~/Downloads/muse --mensagem "Adiciona Aula 1 e 2"

Ou, sem argumento, ele pergunta a origem e a mensagem.
"""
import argparse
import shutil
import subprocess
import sys
from pathlib import Path


def run(cmd, cwd):
    print("$", " ".join(cmd))
    result = subprocess.run(cmd, cwd=cwd, text=True, capture_output=True)
    if result.stdout:
        print(result.stdout)
    if result.stderr:
        print(result.stderr, file=sys.stderr)
    if result.returncode != 0:
        sys.exit(result.returncode)
    return result


def main():
    parser = argparse.ArgumentParser(description="Sobe arquivos do Muse para o GitHub.")
    parser.add_argument("--origem", help="Pasta com os arquivos baixados do Muse")
    parser.add_argument("--mensagem", default="Adiciona arquivos do Muse", help="Mensagem do commit")
    parser.add_argument("--repo", default=".", help="Pasta do repositório Git (padrão: pasta atual)")
    args = parser.parse_args()

    origem = Path(args.origem) if args.origem else Path(input("Pasta com os arquivos do Muse: ").strip()).expanduser()
    mensagem = args.mensagem if args.mensagem else input("Mensagem do commit: ").strip()
    repo = Path(args.repo).expanduser().resolve()

    if not origem.is_dir():
        print(f"Origem não encontrada: {origem}")
        sys.exit(1)
    if not (repo / ".git").is_dir():
        print(f"Não é um repositório Git: {repo}")
        sys.exit(1)

    arquivos = [p for p in origem.rglob("*") if p.is_file()]
    if not arquivos:
        print("Nenhum arquivo na origem.")
        sys.exit(1)

    print(f"Copiando {len(arquivos)} arquivo(s) para {repo}...")
    for arquivo in arquivos:
        destino = repo / arquivo.relative_to(origem)
        destino.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(arquivo, destino)
        print(" -", arquivo.relative_to(origem))

    run(["git", "status", "--short"], cwd=repo)
    run(["git", "add", "-A"], cwd=repo)
    run(["git", "commit", "-m", mensagem], cwd=repo)
    run(["git", "push"], cwd=repo)
    print("Pronto. Arquivos no GitHub.")


if __name__ == "__main__":
    main()
