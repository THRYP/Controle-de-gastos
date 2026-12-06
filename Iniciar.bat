@echo off
chcp 65001 >nul
title Controle de Gastos
cd /d "%~dp0"

if not exist "venv\Scripts\python.exe" (
    echo Criando ambiente virtual pela primeira vez...
    python -m venv venv
    if errorlevel 1 (
        echo.
        echo ERRO: Python nao encontrado. Instale o Python 3 em https://www.python.org/downloads/
        echo Ou baixe o executavel pronto (.exe) em Releases no GitHub.
        pause
        exit /b 1
    )
    echo Instalando dependencias...
    venv\Scripts\pip.exe install -r requirements.txt
)

venv\Scripts\python.exe desktop.py
pause
