import socket
import sys  

def verificar_porta(host, porta):
    """Verifica se uma porta está aberta em um host."""
    try:
        # Cria um socket TCP
        s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        
        # Define timeout de 2 segundos (ESSENCIAL!)
        s.settimeout(2)
        
        # Tenta conectar. Retorna 0 se sucesso.
        resultado = s.connect_ex((host, porta))
        
        # Fecha o socket — libera o recurso
        s.close()
        
        # Se resultado == 0, a conexão foi feita: porta aberta!
        if resultado == 0:
            return True
        else:
            return False
            
    except socket.error as erro:
        # Erro inesperado (host não existe, sem rede, etc.)
        print(f"Erro: {erro}")
        return False
    
# Bloco principal — executa quando rodamos o arquivo
if __name__ == "__main__":
    
    # Verifica se foram passados os 2 argumentos: IP e porta
    if len(sys.argv) != 3:
        print("Uso: python scanner.py <IP> <porta>")
        print("Exemplo: python scanner.py 192.168.1.1 80")
        sys.exit(1)  # encerra o programa com erro
    
    host = sys.argv[1]         # ex: "192.168.1.1"
    porta = int(sys.argv[2])  # converte string para número inteiro
    
    print(f"\nEscaneando {host}:{porta}...")
    
    if verificar_porta(host, porta):
        print(f"[ABERTA] Porta {porta} está ABERTA em {host}")
    else:
        print(f"[FECHADA] Porta {porta} está fechada em {host}")