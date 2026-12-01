# Assistente Virtual

Aplicação desktop pessoal de assistente virtual, desenvolvida em Python, com interface gráfica PySide6 e armazenamento local SQLite.

O projeto está a ser desenvolvido de forma modular e incremental, com o objetivo de centralizar ferramentas e funcionalidades úteis para o dia a dia.

## Funcionalidades

### Garantias

- Registo e gestão de produtos com garantia.
- Acompanhamento dos prazos de garantia.
- Organização da informação relativa aos produtos.

### Receitas

- Criar, consultar, editar e eliminar receitas.
- Organização por categorias.
- Registo de ingredientes e preparação.
- Tempo de preparação e número de doses.
- Notas adicionais.
- Fotografias das receitas.
- Armazenamento local das fotografias.

### Calendário

- Módulo em preparação.
- A gestão de eventos ainda não está implementada.

### Futuras funcionalidades

O projeto poderá evoluir com novos módulos e ferramentas, mantendo uma arquitetura modular.

## Tecnologias

- **Python** — linguagem principal.
- **PySide6** — interface gráfica.
- **SQLite** — base de dados local.
- **Git** — controlo de versões.

## Instalação e execução (Windows)

### 1. Instalar Python

Instalar uma versão compatível de Python e garantir que está disponível no terminal.

### 2. Clonar o repositório

```bash
git clone https://github.com/Aftom99/VirtualAssistant.git
```

Entrar na pasta do projeto:

```bash
cd VirtualAssistant
```

### 3. Criar um ambiente virtual

```powershell
python -m venv .venv
```

### 4. Ativar o ambiente virtual

PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

Command Prompt (CMD):

```bat
.\.venv\Scripts\activate.bat
```

### 5. Instalar dependências

```bash
pip install -r requirements.txt
```

### 6. Executar a aplicação

```bash
python main.py
```

## Testes

O projeto possui testes automatizados para validar componentes importantes da aplicação.

Para executar os testes, instalar o `pytest` no ambiente de desenvolvimento, caso ainda não esteja instalado:

```bash
pip install pytest
```

Executar todos os testes:

```bash
pytest
```

## Estrutura do projeto

```text
VirtualAssistant/
│
├── app/          # Componentes base e lógica da aplicação
├── modules/      # Funcionalidades independentes
├── ui/           # Interface gráfica
├── data/         # Dados locais da aplicação
├── tests/        # Testes automatizados
├── docs/         # Documentação do projeto
├── main.py       # Ponto de entrada
└── requirements.txt
```

A estrutura pode evoluir à medida que novas funcionalidades forem desenvolvidas.

## Dados e privacidade

A aplicação utiliza armazenamento local.

- A base de dados SQLite é armazenada localmente.
- As fotografias das receitas são guardadas localmente.
- Os dados pessoais da aplicação não devem ser incluídos no repositório Git.
- Os dados locais não são sincronizados automaticamente com serviços externos.

## Desenvolvimento

O projeto é desenvolvido de forma incremental, procurando manter:

- Arquitetura modular.
- Separação entre lógica, dados e interface.
- Compatibilidade com Windows.
- Dependências reduzidas.
- Testes automatizados.
- Documentação atualizada.

Antes de alterações significativas, consultar a documentação existente na pasta `docs/`.

### Fluxo de desenvolvimento

1. Implementar a alteração.
2. Executar os testes.
3. Validar manualmente a interface, quando aplicável.
4. Rever as alterações.
5. Criar um commit Git.
6. Enviar as alterações para o GitHub.

## Estado do projeto

O Assistente Virtual encontra-se em desenvolvimento ativo. As funcionalidades existentes e o roadmap estão documentados na pasta `docs/`.

As funcionalidades podem evoluir e a estrutura da aplicação pode sofrer alterações ao longo do desenvolviment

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
