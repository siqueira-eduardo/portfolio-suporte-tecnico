"""Procura sinais de ataque de senha em um log de SSH.

Uso: python analisar_log.py auth-exemplo.log
"""
import re
import sys
from collections import defaultdict
from datetime import datetime, timedelta

PADRAO = re.compile(
    r"^(\S+) \S+ sshd\[\d+\]: (Failed|Accepted) password for (?:invalid user )?(\S+) from (\S+)"
)
JANELA = timedelta(minutes=5)
MINIMO_FALHAS = 10  # falhas do mesmo IP dentro da janela
MINIMO_USUARIOS = 5  # usuários diferentes tentados pelo mesmo IP


def ler(caminho):
    eventos = []
    with open(caminho, encoding="utf-8") as arquivo:
        for linha in arquivo:
            achado = PADRAO.match(linha)
            if achado:
                quando, tipo, usuario, ip = achado.groups()
                eventos.append((datetime.fromisoformat(quando), tipo == "Accepted", usuario, ip))
    return sorted(eventos)


def maior_rajada(horarios):
    """Maior quantidade de falhas dentro de uma janela de tempo."""
    maior = inicio = 0
    for fim, horario in enumerate(horarios):
        while horario - horarios[inicio] > JANELA:
            inicio += 1
        maior = max(maior, fim - inicio + 1)
    return maior


def analisar(eventos):
    por_ip = defaultdict(list)
    for evento in eventos:
        por_ip[evento[3]].append(evento)

    alertas = []
    for ip, lista in por_ip.items():
        falhas = [e for e in lista if not e[1]]
        usuarios = {e[2] for e in falhas}
        rajada = maior_rajada([e[0] for e in falhas])

        if rajada >= MINIMO_FALHAS:
            alertas.append(("ALTA", ip, f"força bruta: {rajada} falhas em até 5 minutos"))
            for quando, entrou, usuario, _ in lista:
                anteriores = [f for f in falhas if f[2] == usuario and timedelta(0) <= quando - f[0] <= JANELA]
                if entrou and len(anteriores) >= MINIMO_FALHAS:
                    alertas.append(("CRÍTICA", ip, f"login aceito para '{usuario}' às {quando:%H:%M:%S}, após {len(anteriores)} falhas"))
        if len(usuarios) >= MINIMO_USUARIOS:
            alertas.append(("MÉDIA", ip, f"vários usuários testados: {', '.join(sorted(usuarios))}"))

    ordem = {"CRÍTICA": 0, "ALTA": 1, "MÉDIA": 2}
    return sorted(alertas, key=lambda a: ordem[a[0]])


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    eventos = ler(sys.argv[1])
    print(f"{len(eventos)} tentativas de login lidas\n")
    alertas = analisar(eventos)
    for gravidade, ip, descricao in alertas:
        print(f"[{gravidade}] {ip}: {descricao}")
    if not alertas:
        print("Nenhum sinal encontrado com os limites atuais.")
