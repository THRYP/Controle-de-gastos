"""Inicializador desktop/portável do Controle de Gastos.

Inicia o servidor local em 127.0.0.1, garante a criação do .env com SECRET_KEY
aleatória na primeira execução e abre o navegador automaticamente.
"""

import os
import secrets
import socket
import sys
import threading
import webbrowser


def _pasta_dados():
    if getattr(sys, "frozen", False):
        exe_dir = os.path.dirname(os.path.abspath(sys.executable))
        if os.access(exe_dir, os.W_OK):
            return exe_dir
        pasta = os.path.join(
            os.environ.get("LOCALAPPDATA") or os.path.expanduser("~"),
            "ControleDeGastos",
        )
        os.makedirs(pasta, exist_ok=True)
        return pasta
    return os.path.dirname(os.path.abspath(__file__))


def _garantir_env_inicial(pasta):
    caminho = os.path.join(pasta, ".env")
    if os.path.isfile(caminho):
        return
    chave = secrets.token_hex(32)
    conteudo = (
        "# Gerado automaticamente na primeira execução do Controle de Gastos\n"
        f"SECRET_KEY={chave}\n"
        "FLASK_DEBUG=false\n"
        "FLASK_HOST=127.0.0.1\n"
        "FLASK_PORT=5000\n"
        "DATABASE_PATH=gastos.db\n"
        "SESSION_LIFETIME_HOURS=8\n"
    )
    with open(caminho, "w", encoding="utf-8") as f:
        f.write(conteudo)


def _encontrar_porta_livre(host="127.0.0.1", preferida=5000):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        if s.connect_ex((host, preferida)) != 0:
            return preferida
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        s.bind((host, 0))
        return s.getsockname()[1]


def main():
    pasta = _pasta_dados()
    _garantir_env_inicial(pasta)

    # Importar app após garantir o .env inicial
    from app import app, _ler_int_env

    host = "127.0.0.1"
    porta_desejada = _ler_int_env("FLASK_PORT", 5000)
    porta = _encontrar_porta_livre(host, porta_desejada)
    url = f"http://{host}:{porta}/login"

    print("=" * 60)
    print("  Controle de Gastos — Planejamento Financeiro Pessoal")
    print("=" * 60)
    print(f"  Aplicação rodando em: {url}")
    print(f"  Pasta dos seus dados: {pasta}")
    print()
    print("  O navegador será aberto automaticamente.")
    print("  Mantenha esta janela aberta enquanto utiliza o aplicativo.")
    print("  Para encerrar, feche esta janela ou pressione Ctrl+C.")
    print("=" * 60)

    if os.environ.get("NO_BROWSER", "").strip().lower() not in ("1", "true", "sim"):
        threading.Timer(1.2, lambda: webbrowser.open(url)).start()

    app.run(host=host, port=porta, debug=False, use_reloader=False, threaded=True)


if __name__ == "__main__":
    main()
