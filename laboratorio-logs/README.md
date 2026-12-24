# Laboratório: ataque de senha em um log de SSH

Exercício de análise de logs, no estilo do trabalho de um SOC Nível 1: encontrar o sinal, avaliar a gravidade, registrar e escalar.

**Os dados são fictícios.** O log é gerado por script, e os endereços externos usam faixas reservadas para documentação (RFC 5737).

## Como rodar

Requer Python 3.8 ou superior, sem instalar nada.

```bash
cd laboratorio-logs
python analisar_log.py auth-exemplo.log
```

Resultado:

```text
36 tentativas de login lidas

[CRÍTICA] 203.0.113.45: login aceito para 'suporte' às 02:15:44, após 24 falhas
[ALTA] 203.0.113.45: força bruta: 24 falhas em até 5 minutos
[MÉDIA] 198.51.100.23: vários usuários testados: admin, ana, backup, bruno, root, teste
```

| Arquivo | Função |
|---|---|
| `gerar_log.py` | Cria o log fictício, sempre igual |
| `auth-exemplo.log` | Log usado no exercício |
| `analisar_log.py` | Agrupa as tentativas por IP e aplica as regras |

## Registro do incidente

| Campo | Conteúdo |
|---|---|
| Resumo | Possível comprometimento da conta `suporte` no servidor `srv-lab` |
| Período | 01/12/2026, das 02:14:00 às 02:15:44 |
| Origem | `203.0.113.45` |
| Evidência | 24 falhas de senha seguidas de 1 login aceito, em menos de 2 minutos |
| Gravidade | Crítica: o acesso foi aceito, não é só uma tentativa |
| Classificação | [T1110.001](https://attack.mitre.org/techniques/T1110/001/), adivinhação de senha (MITRE ATT&CK) |

**O que ainda não se sabe:** o que foi feito depois do login. Este log só mostra as tentativas de entrada. Seria preciso ver os comandos executados, novos usuários, tarefas agendadas e conexões de saída.

**Encaminhamento:** escalar imediatamente ao Nível 2, preservar os logs e recomendar, conforme o procedimento da empresa, isolar o servidor, encerrar as sessões e trocar a senha da conta.

**Segundo sinal:** `198.51.100.23` tentou seis usuários, uma vez cada, sem sucesso. É pouco por conta, por isso um limite de falhas por usuário não perceberia. Registrar e monitorar.

**Descartado:** `bruno` errou a senha uma vez e entrou 12 segundos depois, do endereço interno de sempre. É compatível com erro de digitação.

## Prevenção

- Login por chave em vez de senha.
- SSH acessível somente pela VPN ou por endereços autorizados.
- Bloqueio temporário após várias falhas.
- Autenticação em dois fatores.

## Limites do script

- Um ataque lento, com uma tentativa a cada 10 minutos, passa despercebido.
- Um ataque distribuído em muitos IPs também, porque a contagem é por IP.
- Os limites (10 falhas em 5 minutos, 5 usuários) servem para este exercício. Em ambiente real, precisam ser ajustados ao uso normal da rede.
