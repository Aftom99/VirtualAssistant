# Arquitetura — Estado observado

## Camadas atuais

- `main.py`: ponto de entrada; cria QApplication, inicializa DB e mostra a janela.
- `app/database.py`: ligação SQLite, inicialização/migração de tabelas e operações CRUD.
- `ui/main_window.py`: janela principal, navegação lateral e instanciação das páginas.
- `modules/<module>/page.py`: páginas PySide6; atualmente incluem UI, validação e chamadas diretas à camada database.

## Fluxo

`main.py` → inicialização SQLite → `MainWindow` → página selecionada → funções de `app/database.py` → SQLite.

## Decisões/observações

- A estrutura por módulos é um bom ponto de partida e deve ser preservada.
- A camada de dados centralizada é positiva, embora `database.py` esteja a crescer para concentrar operações de vários módulos.
- As páginas de Garantias e Funcionalidades futuras têm lógica de UI e regras/validação no mesmo ficheiro. Não é necessário refatorar já, mas convém separar gradualmente regras de negócio quando os módulos crescerem.
- O `QStackedWidget` e os botões da sidebar estão ligados por índices fixos. É simples e adequado ao tamanho atual, mas pode ficar frágil quando forem adicionados muitos módulos.
- O caminho da DB é calculado a partir da localização do código, o que torna a execução previsível dentro da pasta do projeto; mais tarde, para distribuição, será importante definir uma localização de dados do utilizador.

## Estrutura-alvo incremental (não implementar já)

```text
VirtualAssistant/
├── main.py
├── app/
│   ├── database.py
│   └── ...
├── modules/
│   └── warranties/
│       ├── page.py
│       ├── service.py   # regras de negócio, quando fizer sentido
│       └── ...
├── ui/
├── tests/
├── docs/
├── requirements.txt
└── .gitignore
```
