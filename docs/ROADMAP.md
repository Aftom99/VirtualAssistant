# Roadmap — Assistente Virtual

> Roadmap de desenvolvimento incremental. As prioridades podem ser ajustadas conforme dependências, estabilidade e necessidades do projeto.

## P0 — Fundação e fiabilidade

- [x] Configurar Git e manter o projeto versionado.
- [x] Criar README inicial.
- [x] Criar testes automatizados para Garantias.
- [x] Criar testes para operações de base de dados.
- [x] Implementar testes para Receitas.
- [x] Implementar testes para armazenamento de fotografias.
- [x] Validar integração das fotografias na interface.
- [ ] Rever `.gitignore` e garantir que ambientes virtuais, caches e dados locais não são incluídos indevidamente.
- [ ] Confirmar e documentar dependências e ambiente de execução.
- [ ] Definir estratégia de backup da base de dados.
- [ ] Melhorar documentação de instalação e utilização.

## P1 — Melhorias dos módulos existentes

### Garantias
- [ ] Pesquisa e filtros.
- [ ] Informação adicional do produto e loja.
- [ ] Anexos de recibos/faturas.
- [ ] Rever validações e casos limite.
- [ ] Melhorar feedback de erros.

### Receitas
- [ ] Pesquisa de receitas.
- [ ] Filtros por categoria.
- [ ] Favoritos.
- [ ] Melhorar apresentação e navegação da coleção.
- [ ] Avaliar futuras funcionalidades sem comprometer o MVP atual.

## P2 — Calendário

- [ ] Definir modelo de evento.
- [ ] Criar tabela SQLite e operações de base de dados.
- [ ] Implementar criação, edição, consulta e eliminação de eventos.
- [ ] Criar visualização mensal.
- [ ] Navegação entre meses.
- [ ] Definir categorias de eventos.
- [ ] Implementar lembretes após estabilizar o modelo de eventos.

## P3 — Experiência geral e arquitetura

- [ ] Melhorar página inicial com resumo e atalhos.
- [ ] Rever navegação para evitar dependência de índices fixos.
- [ ] Definir sistema global de notificações.
- [ ] Uniformizar estilos, validações e feedback da interface.
- [ ] Separar lógica de negócio das páginas quando o crescimento dos módulos justificar.

## P4 — Funcionalidades futuras

- [ ] Lista de compras.
- [ ] Planeamento semanal de refeições.
- [ ] Aplicação móvel.
- [ ] Sincronização.
- [ ] Múltiplas pessoas e contas.
- [ ] Assistente AI.

Estas funcionalidades dependem de decisões futuras sobre arquitetura, segurança, armazenamento e sincronização. Não devem ser iniciadas antes de existir uma base suficientemente estável.

## Processo de desenvolvimento

Para cada funcionalidade:

1. Rever código e arquitetura existentes.
2. Definir o objetivo e o âmbito.
3. Implementar de forma incremental.
4. Criar ou atualizar testes.
5. Validar manualmente a interface quando aplicável.
6. Atualizar documentação.
7. Criar commit quando o milestone estiver concluído.
