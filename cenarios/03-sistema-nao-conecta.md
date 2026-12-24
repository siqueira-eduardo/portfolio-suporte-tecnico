# Sistema da loja não conecta ao servidor

*Cenário de estudo.*

**Relato:** "O sistema de vendas não abre no caixa 2. Diz que não conectou ao banco de dados. O caixa 1 está vendendo."

## Prioridade

Um caixa parado reduz o atendimento, mas a loja continua vendendo. A prioridade é alta, sem ser parada total. Se os dois caixas falhassem, a suspeita principal passaria a ser o servidor.

## Diagnóstico

Neste cenário, o servidor se chama `SERVIDOR` e o banco usa a porta `3050`. Nome e porta variam conforme o sistema: confirme na documentação ou com o fornecedor.

| Passo | Comando no caixa 2 | Resultado | O que indica |
|---|---|---|---|
| 1 | `ipconfig` | IP válido na mesma rede do caixa 1 | A rede do caixa 2 está bem |
| 2 | `ping SERVIDOR` | Responde de `192.168.0.50` | O nome aponta para esse endereço |
| 3 | `ping SERVIDOR` no caixa 1 | Responde de `192.168.0.20` | Os dois caixas procuram máquinas diferentes |
| 4 | `Test-NetConnection 192.168.0.20 -Port 3050` (PowerShell) | `TcpTestSucceeded : True` | O banco está acessível no endereço certo |
| 5 | Abrir `C:\Windows\System32\drivers\etc\hosts` | Linha antiga: `192.168.0.50 SERVIDOR` | Endereço fixado à mão, desatualizado |

O passo 2 sozinho enganaria: o ping respondeu, mas de **outra máquina**. Comparar com o caixa que funciona revelou a diferença.

## Causa, solução e validação

- **Causa:** o endereço do servidor mudou e o arquivo `hosts` do caixa 2 ainda apontava para o antigo.
- **Solução:** corrigir a linha, com autorização e uma cópia do arquivo original.
- **Validação:** abrir o sistema e fazer uma consulta. Não fazer venda de teste sem combinar, porque pode gerar documento fiscal.
- **Prevenção:** reservar um endereço fixo para o servidor e registrar isso na documentação da loja.

## Quando escalar

Se a porta não responder em nenhum caixa, acionar o fornecedor do sistema. Não reiniciar o serviço do banco nem mexer nos arquivos dele sem orientação e sem backup confirmado.
