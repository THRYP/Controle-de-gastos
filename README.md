# Controle de Gastos — Planejamento Financeiro Pessoal

> **Aviso Acadêmico:** Este projeto é um **trabalho universitário em versão de teste/demonstração**, desenvolvido para o componente curricular **Projeto de Extensão I — Ciência da Computação**. O código é aberto sob a licença MIT para avaliação, testes, forks e melhorias pela comunidade.

Aplicação para controle financeiro pessoal e educação financeira comunitária desenvolvida em **Python + Flask + SQLite**, com gestão de lançamentos, faturas de cartão de crédito, metas financeiras, leitura automática de extratos bancários, login por e-mail/senha (e Google opcional), abas interativas por setor e painel administrativo com isolamento total de dados por usuário.

- **Autor:** Ricardo Alves Peres Junior
- **Licença:** [MIT](LICENSE) — livre para avaliação e modificação por qualquer pessoa.

---

## 📥 Baixar e Usar (Windows — Sem precisar instalar Python)

[![Baixar para Windows (.zip)](https://img.shields.io/badge/📥%20Baixar%20para%20Windows-ControleDeGastos.zip-4f46e5?style=for-the-badge)](https://github.com/THRYP/Controle-de-gastos/releases/latest/download/ControleDeGastos-Windows.zip)
[![Ver todas as versões](https://img.shields.io/badge/Releases-Todas%20as%20vers%C3%B5es-10b981?style=for-the-badge)](https://github.com/THRYP/Controle-de-gastos/releases/latest)

**Como abrir em 3 passos simples:**
1. Clique no botão azul acima para baixar **`ControleDeGastos-Windows.zip`** (ou acesse a aba **[Releases](https://github.com/THRYP/Controle-de-gastos/releases/latest)**).
2. Extraia o arquivo `.zip` em qualquer pasta do seu computador.
3. Dê um **duplo clique em `ControleDeGastos.exe`** — o aplicativo abre automaticamente no seu navegador! Clique em **Criar conta gratuita** e comece a usar.

> **Privacidade:** seus dados ficam salvos apenas no seu computador (`gastos.db`, na mesma pasta do programa), sem envio para servidores externos.

---

## Principais Funcionalidades

- **Autenticação, Privacidade e Segurança:**
  - Cadastro e login por **E-mail e Senha** com hash criptográfico (`scrypt`), além de suporte opcional a **Login com Google (OAuth 2.0)**.
  - **Painel Administrativo** separado (`/admin/login` e `/admin`) para gerenciar contas sem acesso aos dados financeiros individuais dos usuários.
  - Proteção **CSRF global**, **Rate Limiting** contra força bruta, cookies `HttpOnly`/`SameSite=Lax`, cabeçalhos HTTP de segurança (`CSP`, `X-Frame-Options`, `nosniff`), invalidação imediata de sessão na troca de senha e isolamento estrito por `user_id`.
- **Resumo Financeiro em Abas Interativas (`/`):**
  - Cards principais fixos (guardado, dívidas, patrimônio líquido e sobra/falta do mês).
  - Navegação instantânea sem recarregar a página em **5 setores**: **Gráficos**, **Balanço Mensal** (com sub-filtros), **Movimentações** (com edição rápida de categoria), **Previsão** e **Metas**.
  - Tema claro/escuro sincronizado com gráficos `Chart.js 4`.
- **Lançamentos (`/lancamentos`):**
  - Cadastro, edição, exclusão e marcação rápida de contas pagas/pendentes.
- **Cartão de Crédito (`/cartao`):**
  - Controle de compras parceladas (1 a 48x), divisão exata em centavos, filtro por banco e marcação de fatura paga por mês/banco.
- **Planejamento e Metas (`/planejamento`):**
  - Criação de metas com prazo, aportes, cálculo automático de aporte mensal necessário e barra de progresso.
- **Leitor de Extratos (`/importar`):**
  - Importação de arquivos `.ofx`, `.qfx`, `.csv`, `.txt` e `.pdf` com detecção automática de banco, categorização automática, filtro de duplicados e opção de desfazer lote.

---

## Como Executar a partir do Código-Fonte

### Opção rápida no Windows (com Python instalado)
1. Baixe o repositório em **Code → Download ZIP** (ou `git clone https://github.com/THRYP/Controle-de-gastos.git`).
2. Dê um duplo clique em **`Iniciar.bat`** — ele cria o ambiente virtual, instala as dependências e abre o sistema no navegador automaticamente.

### Opção manual (Windows / Linux / macOS)
1. Clone o repositório e entre na pasta:
   ```bash
   git clone https://github.com/THRYP/Controle-de-gastos.git
   cd Controle-de-gastos
   ```
2. Crie e ative o ambiente virtual:
   ```bash
   python -m venv venv
   # Windows (PowerShell):
   .\venv\Scripts\Activate.ps1
   # Linux/macOS:
   source venv/bin/activate
   ```
3. Instale as dependências:
   ```bash
   pip install -r requirements.txt
   ```
4. Execute com o inicializador desktop (gera `.env` automaticamente e abre o navegador):
   ```bash
   python desktop.py
   ```
   *(Ou copie `.env.exemplo` para `.env`, personalize as variáveis e rode `python app.py`.)*

---

## Estrutura do Projeto

- `desktop.py` — Inicializador portável que gera `.env`, encontra porta livre e abre o navegador
- `Iniciar.bat` — Atalho de 1 clique no Windows para rodar direto do código-fonte
- `app.py` — Aplicação Flask, regras de negócio, segurança, autenticação e rotas SQLite
- `extrato_parser.py` — Parser de extratos bancários (`.ofx`, `.qfx`, `.csv`, `.txt`, `.pdf`)
- `wsgi.py` — Ponto de entrada WSGI para produção
- `templates/` — Templates HTML (Jinja2)
- `static/` — Folha de estilos (`style.css`), gráficos (`graficos.js`) e imagens
- `.github/workflows/release.yml` — Build automática do executável `.exe` e publicação em Releases
- `.env.exemplo` — Modelo de variáveis de ambiente
