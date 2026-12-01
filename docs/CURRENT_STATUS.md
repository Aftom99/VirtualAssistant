# Assistente Virtual — Estado Atual

> Estado atualizado após o milestone de integração de fotografias no módulo Receitas. A informação reflete as funcionalidades implementadas e validadas durante o desenvolvimento.

## Visão geral

Aplicação desktop pessoal desenvolvida em Python, com interface PySide6 e base de dados SQLite. O projeto utiliza uma arquitetura modular, com funcionalidades organizadas por módulos.

## Módulos

### Garantias — Implementado
- Criar, consultar, editar e eliminar garantias.
- Registar produto, data de compra e duração da garantia.
- Calcular data de expiração e tempo restante.
- Ordenação na tabela.
- Indicadores visuais de proximidade da expiração.
- Testes automatizados para lógica de datas e operações de base de dados.

### Funcionalidades futuras — Implementado
- Adicionar ideias.
- Editar e eliminar ideias.
- Associar ideias a páginas da aplicação.
- Persistência em SQLite.

### Calendário — Placeholder
- Página base implementada.
- Ainda sem eventos persistentes, CRUD, navegação temporal ou lembretes.

### Receitas — MVP implementado
- Criar receitas.
- Listar receitas.
- Consultar detalhes.
- Editar receitas.
- Eliminar receitas.
- Campos: nome, categoria, ingredientes, preparação, tempo de preparação, doses, notas e fotografia.
- Armazenamento de fotografias local.
- Redimensionamento de imagens grandes.
- Suporte para JPG, JPEG, PNG e WEBP.
- Substituição e remoção de fotografias.
- Limpeza de fotografias quando são removidas receitas ou imagens.

## Base de dados

SQLite.

Tabelas e funcionalidades incluem:
- Garantias.
- Funcionalidades futuras.
- Receitas.

O sistema inclui inicialização da base de dados e migrações para suportar alterações ao esquema, incluindo campos adicionais para receitas.

## Testes automatizados

Última execução confirmada:

**32 testes — todos aprovados**

Distribuição:
- Garantias: 8 testes.
- Base de dados geral: 6 testes.
- Fotografias das receitas: 8 testes.
- Base de dados das receitas: 10 testes.

## Estado atual

A aplicação encontra-se em desenvolvimento incremental. Os módulos Garantias e Funcionalidades futuras estão implementados, o módulo Receitas possui um MVP funcional e o Calendário continua por desenvolver.

A prioridade é continuar a melhorar a fiabilidade, testar as funcionalidades existentes e desenvolver novos módulos de forma organizada, sem refatorações desnecessárias.
