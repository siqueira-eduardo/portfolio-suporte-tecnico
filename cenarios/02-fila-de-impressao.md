# Impressora não imprime e a fila travou

*Cenário de estudo.*

**Relato:** "Mandei imprimir várias vezes e não sai nada. Agora nem consigo apagar da fila."

## Diagnóstico

| Passo | Verificação | Resultado | O que indica |
|---|---|---|---|
| 1 | Painel da impressora | Ligada, com papel e sem alerta | O equipamento parece bem |
| 2 | Imprimir de outro computador | Imprime normalmente | A falha está no primeiro computador |
| 3 | Fila de impressão | Primeiro documento parado em "Excluindo" | Um arquivo travado segura os demais |

## Solução

Antes de limpar a fila, avise o usuário: **todos os documentos pendentes neste computador serão perdidos** e terão de ser enviados de novo. Se o computador for um servidor de impressão, o serviço para para todos, e isso precisa ser combinado antes.

No Prompt de Comando como administrador:

```bat
net stop spooler
del /Q "%systemroot%\System32\spool\PRINTERS\*.*"
net start spooler
```

## Validação e prevenção

- **Validação:** página de teste e, depois, o documento original do usuário.
- **Causa confirmada:** arquivo travado na fila do Windows.
- **Prevenção:** se voltar a acontecer com o mesmo arquivo, o problema está nele. Se acontecer com vários, atualizar o driver pelo site do fabricante.
- **Orientação:** quando não sair, conferir a fila antes de mandar imprimir de novo.
