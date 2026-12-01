# Decisões arquiteturais

## Decisões confirmadas nesta auditoria
- Preservar a arquitetura modular existente e evoluir incrementalmente.
- Não executar refatorações grandes sem necessidade clara.
- Não alterar código nem a base de dados durante a auditoria inicial.
- A auditoria baseia-se no ZIP fornecido; o estado local pode ser mais recente.

## Decisões pendentes
- A base de dados local deve ser versionada no Git, ignorada, ou existir uma DB de exemplo separada?
- Qual a versão de Python e PySide6 usada atualmente no ambiente de desenvolvimento?
- Qual o próximo módulo prioritário: melhorar Garantias ou começar a implementação do Calendário?
- Definir formato/localização para backups e dados persistentes quando a aplicação for distribuída.
