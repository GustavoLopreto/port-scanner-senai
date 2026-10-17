# Python Port Scanner

> *A TCP port scanner built from scratch in Python, evolving from a single-port check to a multithreaded scanner with banner grabbing and report export.*

Scanner de portas TCP escrito **do zero** em Python, desenvolvido como atividade prática do curso de Segurança Cibernética (SENAI). O projeto evolui em **três fases**, cada uma adicionando uma capacidade nova.

## 🎯 Objetivo

Entender, na prática, como um scanner de portas funciona por baixo do capô — usando `sockets` diretamente, sem bibliotecas prontas de scanning — e evoluí-lo incrementalmente.

## 🧩 Fases

| Fase | Arquivo | O que faz |
|---|---|---|
| 1 | `fase1scanner.py` | Verifica **uma porta** em um host via `connect_ex`, com timeout. |
| 2 | `fase2scanner.py` | Varre um **intervalo de portas** de forma sequencial. |
| 3 | `fase3scanner.py` | Varredura **multithreaded** (100 threads), **banner grabbing**, identificação de serviço e **exportação de relatório** em TXT e CSV. |

## 🛠️ Tecnologias

`Python 3` · `socket` · `threading` / `ThreadPoolExecutor` · banner grabbing

## ▶️ Como executar

```bash
# Fase 1 — porta única
py fase1scanner.py <host> 80

# Fase 3 — range com multithreading
py fase3scanner.py <host> 1-1024
```

> Use apenas em **hosts que você tem autorização** para testar (seus próprios, ou laboratórios autorizados).

## 📚 O que aprendi

- Como uma conexão TCP revela se uma porta está aberta (`connect_ex` e códigos de retorno).
- O ganho de desempenho do **multithreading** numa tarefa limitada por I/O de rede.
- **Banner grabbing** para identificar o serviço por trás da porta.
- A diferença entre escrever a ferramenta e apenas usar uma pronta como o `nmap`.

## 🔒 Nota de segurança

Repositório sanitizado: arquivos de resultado de varredura (com endereços de laboratório) foram removidos. Ferramenta **educacional**; varredura de portas sem autorização pode ser ilegal.
