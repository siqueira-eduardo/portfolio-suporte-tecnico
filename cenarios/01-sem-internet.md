# Computador conectado, mas sem internet

*Cenário de estudo.*

**Relato:** "O computador diz que está na rede, mas nenhum site abre. O da mesa ao lado funciona."

## Primeira conclusão

Se o computador ao lado funciona na mesma rede, o provedor e o roteador provavelmente estão bem. A busca começa neste equipamento, no cabo e na porta dele.

## Diagnóstico

| Passo | Comando | Resultado | O que indica |
|---|---|---|---|
| 1 | `ipconfig /all` | IP `169.254.18.7`, sem gateway | O Windows não recebeu endereço do DHCP e criou um sozinho |
| 2 | `ipconfig /renew` | Erro de tempo esgotado ao contatar o DHCP | O pedido não chega ao servidor, ou a resposta não volta |
| 3 | Trocar o cabo por um que funciona | Recebe `192.168.0.34` e gateway `192.168.0.1` | O cabo era a causa |
| 4 | `ping 192.168.0.1` | Responde | A rede local está bem |
| 5 | `nslookup exemplo.com` | Resolve o nome | O DNS está bem |

O endereço `169.254.x.x` (APIPA) é a pista principal: ele aparece quando a placa está ativa, mas não consegue falar com o DHCP.

## Causa, solução e validação

- **Causa:** cabo de rede com defeito.
- **Solução:** troca do cabo e descarte do antigo, para não voltar ao uso.
- **Validação:** o usuário abriu dois sites e o sistema que utiliza.

## Se o cabo não resolvesse

1. Testar outra porta do switch.
2. Conferir se a placa está configurada para obter IP automaticamente.
3. Verificar se o DHCP ainda tem endereços livres, caso outros equipamentos novos também falhem.
4. Escalar para a equipe de rede com os resultados acima.
