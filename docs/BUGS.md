# Bugs, riscos e observações da auditoria

> Os pontos abaixo são riscos/questões identificados por inspeção do código; não foram todos reproduzidos em execução.

## Prioridade alta / fundação
- **Ausência de testes automatizados**: não existe pasta de testes no ZIP. As regras de cálculo de garantia são candidatas a testes unitários.
- **Ambiente/runtime não validado**: PySide6 não está instalado neste ambiente de auditoria; apenas foi feita validação de sintaxe.
- **Dependências não documentadas**: não foi encontrado requirements.txt nem documentação de instalação.
- **ZIP pesado e pouco portátil**: inclui `.venv`, `__pycache__`, bytecode e DB; partilhas futuras devem excluir ambiente e caches.

## Melhorias técnicas
- `app/database.py` mistura operações de vários módulos num único ficheiro. Ainda é aceitável para a dimensão atual, mas pode crescer demasiado.
- Operações de edição de Garantias executam três updates separados. Cada operação é transacional por contexto, mas uma falha intermédia pode deixar uma edição parcialmente aplicada; idealmente atualizar os três campos numa única operação.
- `update_warranty_field` usa SQL dinâmico para o nome da coluna, mas protege-o com uma whitelist, o que reduz o risco.
- `MainWindow` usa índices fixos no `QStackedWidget`; uma futura expansão pode tornar a navegação difícil de manter.
- O cálculo/formatamento de datas deve ser coberto por testes, especialmente anos bissextos, expiração hoje, expiração passada e períodos próximos de 6/12 meses.
- A cor de expiração não comunica estado por texto/legenda; pode ser útil complementar a cor para acessibilidade.

## Não classificados como bugs
- Calendário é atualmente uma página placeholder, não uma implementação incompleta que esteja necessariamente avariada.
- A base de dados contém dados reais de teste/uso; não alterar nem apagar durante a auditoria.
