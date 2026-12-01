# Assistente Virtual

Aplicação desktop pessoal de assistente virtual, desenvolvida em Python, com interface gráfica PySide6 e armazenamento local SQLite.

## Funcionalidades

- **Garantias:** gestão de garantias e acompanhamento dos respetivos prazos.
- **Funcionalidades futuras:** registo e organização de ideias e funcionalidades a desenvolver.
- **Calendário:** módulo em preparação; ainda não tem gestão de eventos implementada.

> O projeto está em desenvolvimento. As funcionalidades e a estrutura podem evoluir.

## Tecnologias

- Python
- PySide6
- SQLite

## Instalação e execução (Windows)

1. Instalar Python e garantir que está disponível no terminal.
2. Abrir o terminal na pasta do projeto.
3. Criar um ambiente virtual:

   ```powershell
   python -m venv .venv
   ```

4. Ativar o ambiente virtual:

   ```powershell
   .\.venv\Scripts\Activate.ps1
   ```

   Se estiver a utilizar o Command Prompt (CMD), usar:

   ```bat
   .\.venv\Scripts\activate.bat
   ```

5. Instalar as dependências:

   ```powershell
   pip install -r requirements.txt
   ```

6. Iniciar a aplicação:

   ```powershell
   python main.py
   ```

## Estrutura do projeto

- `main.py` — ponto de entrada da aplicação.
- `app/` — componentes e lógica base da aplicação, incluindo acesso à base de dados.
- `modules/` — módulos/funcionalidades da aplicação.
- `ui/` — interface gráfica principal.
- `docs/` — documentação de estado, arquitetura, roadmap, bugs e decisões.

## Dados

A aplicação utiliza SQLite para armazenar dados localmente. Os ficheiros de base de dados não são incluídos no Git, conforme configuração do `.gitignore`.

## Desenvolvimento

O projeto é desenvolvido de forma incremental. Antes de alterações significativas, consultar a documentação em `docs/`.

Fluxo recomendado:

1. Alterar o código.
2. Testar a alteração.
3. Criar um commit Git.
4. Enviar as alterações para o GitHub (`git push`).
