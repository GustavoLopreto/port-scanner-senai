import socket
import sys
import time

def verificar_porta(host, porta):
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        s.settimeout(2)
        resultado = s.connect_ex((host, porta))
        s.close()
        return resultado == 0
    except socket.error:
        return False

def varredura_range(host, porta_inicio, porta_fim):
    portas_abertas = []
    portas_fechadas = 0
    total = porta_fim - porta_inicio + 1
    print(f"\n{'='*50}")
    print(f"Alvo: {host}")
    print(f"Range: {porta_inicio} - {porta_fim} ({total} portas)")
    print(f"{'='*50}\n")
    inicio = time.time()
    for porta in range(porta_inicio, porta_fim + 1):
        if porta % 50 == 0:
            print(f"  Verificando porta {porta}...")
        if verificar_porta(host, porta):
            portas_abertas.append(porta)
            print(f"  [ABERTA] Porta {porta}")
        else:
            portas_fechadas += 1
    fim = time.time()
    duracao = fim - inicio
    print(f"\n{'='*50}")
    print(f"RELATÓRIO FINAL")
    print(f"{'='*50}")
    print(f"Portas abertas:  {len(portas_abertas)}")
    print(f"Portas fechadas: {portas_fechadas}")
    print(f"Tempo total:     {duracao:.2f} segundos")
    if portas_abertas:
        print(f"\nPortas abertas encontradas:")
        for p in portas_abertas:
            print(f"  - Porta {p}")
    return portas_abertas

if __name__ == "__main__":
    if len(sys.argv) != 3:
        print("Uso: python fase2scanner.py <IP> <porta-inicio>-<porta-fim>")
        sys.exit(1)
    host = sys.argv[1]
    partes = sys.argv[2].split("-")
    porta_inicio = int(partes[0])
    porta_fim = int(partes[1])
    varredura_range(host, porta_inicio, porta_fim)