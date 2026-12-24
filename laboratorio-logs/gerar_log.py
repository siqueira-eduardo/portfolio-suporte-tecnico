"""Gera um log de SSH fictício para o laboratório.

Os endereços externos são de faixas reservadas para documentação (RFC 5737),
então não pertencem a ninguém.
"""
import random
from datetime import datetime, timedelta

random.seed(7)  # mesmo resultado em toda execução
linhas = []


def registrar(quando, texto):
    pid = random.randint(1000, 9999)
    linhas.append((quando, f"{quando:%Y-%m-%dT%H:%M:%S} srv-lab sshd[{pid}]: {texto}"))


def falha(quando, usuario, ip, existe=True):
    invalido = "" if existe else "invalid user "
    registrar(quando, f"Failed password for {invalido}{usuario} from {ip} port {random.randint(40000, 60000)} ssh2")


def sucesso(quando, usuario, ip):
    registrar(quando, f"Accepted password for {usuario} from {ip} port {random.randint(40000, 60000)} ssh2")


dia = datetime(2026, 12, 1)

# Uso normal, com um erro de digitação
for hora, usuario, ip in [(8, "ana", "192.168.0.31"), (9, "bruno", "192.168.0.32"), (14, "ana", "192.168.0.31")]:
    sucesso(dia + timedelta(hours=hora, minutes=random.randint(0, 40)), usuario, ip)
falha(dia + timedelta(hours=10, minutes=5), "bruno", "192.168.0.32")
sucesso(dia + timedelta(hours=10, minutes=5, seconds=12), "bruno", "192.168.0.32")

# Muitas senhas contra um usuário, até acertar
t = dia + timedelta(hours=2, minutes=14)
for _ in range(24):
    falha(t, "suporte", "203.0.113.45")
    t += timedelta(seconds=random.randint(2, 6))
sucesso(t, "suporte", "203.0.113.45")

# Poucas tentativas contra vários usuários
t = dia + timedelta(hours=3, minutes=40)
for usuario in ["admin", "root", "teste", "ana", "bruno", "backup"]:
    falha(t, usuario, "198.51.100.23", existe=usuario in ("root", "ana", "bruno"))
    t += timedelta(seconds=50)

linhas.sort()
with open("auth-exemplo.log", "w", encoding="utf-8", newline="\n") as arquivo:
    arquivo.write("\n".join(texto for _, texto in linhas) + "\n")
print(f"{len(linhas)} linhas gravadas em auth-exemplo.log")
