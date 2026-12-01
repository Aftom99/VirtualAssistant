# Roadmap inicial

Prioridades propostas após auditoria do ZIP. Rever com o utilizador antes de assumir como plano definitivo.


## P0 — Fundação e fiabilidade
- [ ] Confirmar estado do Git, branch e commits atuais.
- [ ] Criar `.gitignore` adequado (venv, caches, DB local conforme decisão, logs, builds).
- [ ] Criar `requirements.txt` com dependências reais (mínimo PySide6; confirmar versão Python e ambiente).
- [ ] Criar README com setup, execução e backup da base de dados.
- [ ] Criar cópia de segurança da DB e definir estratégia simples de backup.
- [ ] Adicionar testes para funções puras do módulo Garantias (datas e tempo restante).
- [ ] Corrigir/validar comportamento de ordenação e cores com casos limite.

## P1 — Melhorar módulo Garantias
- [ ] Avaliar pesquisa/filtros.
- [ ] Avaliar informação adicional do produto e loja.
- [ ] Avaliar anexos de recibos/faturas (definir armazenamento antes de implementar).
- [ ] Rever validação de datas e duração (0 anos permitido? definir regra).
- [ ] Melhorar feedback de erro em operações SQLite.

## P2 — Calendário
- [ ] Definir modelo de evento (título, descrição, início/fim, categoria, recorrência, lembrete, estado).
- [ ] Implementar persistência e CRUD.
- [ ] Criar visualização inicial e navegação entre períodos.
- [ ] Integrar notificações apenas após definir o modelo e serviço de lembretes.

## P3 — Plataforma de módulos e experiência geral
- [ ] Melhorar página Início com resumo/atalhos.
- [ ] Rever navegação para evitar índices fixos à medida que o número de módulos aumenta.
- [ ] Definir sistema de notificações global.
- [ ] Estabelecer convenções de UI, estilo e validação.

## P4 — Funcionalidades futuras
- [ ] Lista de compras.
- [ ] Aplicação móvel / sincronização.
- [ ] Múltiplas pessoas e contas.
- [ ] Assistente AI.

Estas ideias têm dependências importantes; por exemplo, sincronização e multiutilizador exigirão decisões sobre arquitetura, segurança e armazenamento. Não devem ser iniciadas antes de estabilizar a fundação.
