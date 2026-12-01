# Bugs, riscos e observações

> Lista de problemas conhecidos e riscos técnicos. Os itens devem ser confirmados antes de serem classificados como bugs reproduzidos.

## Bugs confirmados

Neste momento, não existem bugs confirmados registados neste documento.

## Riscos e melhorias técnicas

### Base de dados
- `app/database.py` centraliza operações de vários módulos e poderá crescer demasiado.
- À medida que o projeto crescer, poderá ser útil separar operações por módulo, mantendo a mudança incremental.
- As migrações de esquema devem continuar a ser testadas para garantir compatibilidade com bases de dados existentes.

### Interface
- A navegação da janela principal utiliza uma estrutura simples que poderá tornar-se mais difícil de manter com muitos módulos.
- É importante manter consistência na validação, mensagens de erro e apresentação visual entre páginas.

### Fotografias das receitas
- As fotografias são armazenadas localmente.
- É importante garantir que operações de edição, cancelamento e eliminação mantêm a base de dados e os ficheiros sincronizados.
- A gestão de caminhos deverá ser revista caso a aplicação venha a ser distribuída ou instalada noutra localização.

### Calendário
- O módulo continua a ser um placeholder.
- Ainda não existem funcionalidades de calendário consideradas bugs, uma vez que a implementação não foi iniciada.

## Testes

Último estado confirmado:

- 32 testes automatizados.
- Todos aprovados na última execução.

Os testes devem continuar a ser executados após alterações a módulos existentes ou à base de dados.

## Registo de novos bugs

Quando for identificado um bug:

1. Registar o comportamento esperado.
2. Registar o comportamento observado.
3. Indicar passos para reproduzir.
4. Identificar o módulo e ficheiros envolvidos.
5. Corrigir.
6. Adicionar teste quando possível.
7. Confirmar a resolução.
