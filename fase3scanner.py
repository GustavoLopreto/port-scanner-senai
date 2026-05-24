import socket
import sys
import time
import threading
from concurrent.futures import ThreadPoolExecutor

def verificar_porta(host, porta):
    """Verifica se uma porta está aberta em um host."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        resultado = s.connect_ex((host, porta))
        s.close()
        return resultado == 0
    except socket.error:
        return False

def pegar_banner(host, porta):
    """Tenta capturar o banner do serviço na porta."""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(3)
        s.connect((host, porta))
        s.send(b"\r\n")
        banner = s.recv(1024).decode("utf-8", errors="ignore").strip()
        s.close()
        if banner:
            return banner[:80]  # limita a 80 caracteres
        return "(sem banner)"
    except:
        return "(sem banner)"

def nome_servico(porta):
    """Retorna o nome do serviço padrão da porta."""
    try:
        return socket.getservbyport(porta)
    except:
        return "desconhecido"

def salvar_resultado(host, portas_abertas, formato="txt"):
    """Salva o resultado da varredura em arquivo."""
    nome = f"resultado_{host.replace('.', '_')}_{int(time.time())}.{formato}"

    if formato == "csv":
        with open(nome, "w") as f:
            f.write("porta,servico,banner\n")
            for p in portas_abertas:
                servico = nome_servico(p)
                banner  = pegar_banner(host, p)
                f.write(f"{p},{servico},{banner}\n")
    else:
        with open(nome, "w") as f:
            f.write(f"Relatório de Varredura\n")
            f.write(f"Host: {host}\n")
            f.write(f"Data: {time.strftime('%d/%m/%Y %H:%M:%S')}\n")
            f.write(f"{'='*50}\n\n")
            for p in portas_abertas:
                servico = nome_servico(p)
                f.write(f"Porta {p:<6} | Serviço: {servico}\n")

    print(f"\nResultado salvo em: {nome}")

def varredura_rapida(host, porta_inicio, porta_fim):
    """Varre portas em paralelo usando múltiplas threads."""

    portas_abertas = []
    lock = threading.Lock()  # evita conflito entre threads
    total = porta_fim - porta_inicio + 1

    print(f"\n{'='*50}")
    print(f"Alvo:  {host}")
    print(f"Range: {porta_inicio} - {porta_fim} ({total} portas)")
    print(f"Modo:  MULTITHREADING (100 threads simultâneas)")
    print(f"{'='*50}\n")

    inicio = time.time()

    def checar(porta):
        if verificar_porta(host, porta):
            servico = nome_servico(porta)
            with lock:
                portas_abertas.append(porta)
                print(f"  [ABERTA] Porta {porta:<6} | Serviço: {servico}")

    with ThreadPoolExecutor(max_workers=100) as executor:
        executor.map(checar, range(porta_inicio, porta_fim + 1))

    fim = time.time()
    duracao = fim - inicio

    portas_abertas_ordenadas = sorted(portas_abertas)

    print(f"\n{'='*50}")
    print(f"RELATÓRIO FINAL")
    print(f"{'='*50}")
    print(f"Portas abertas:  {len(portas_abertas_ordenadas)}")
    print(f"Portas fechadas: {total - len(portas_abertas_ordenadas)}")
    print(f"Tempo total:     {duracao:.2f} segundos")

    if portas_abertas_ordenadas:
        print(f"\nPortas abertas encontradas:")
        for p in portas_abertas_ordenadas:
            servico = nome_servico(p)
            banner  = pegar_banner(host, p)
            print(f"  - Porta {p:<6} | {servico:<15} | Banner: {banner}")

    salvar_resultado(host, portas_abertas_ordenadas, "txt")
    salvar_resultado(host, portas_abertas_ordenadas, "csv")

    return portas_abertas_ordenadas

if __name__ == "__main__":

    if len(sys.argv) != 3:
        print("Uso: python fase3scanner.py <IP> <porta-inicio>-<porta-fim>")
        print("Exemplo: python fase3scanner.py 192.168.56.102 1-1024")
        sys.exit(1)

    host = sys.argv[1]
    partes = sys.argv[2].split("-")
    porta_inicio = int(partes[0])
    porta_fim = int(partes[1])

    varredura_rapida(host, porta_inicio, porta_fim)