from random import randint
import time
import tracemalloc
import os

def menu():
    print("Escolha uma opcao de quantia de numeros no vetor")
    print("[1] Pequena (10.000)")
    print("[2] Media   (100.000)")
    print("[3] Grande  (1.000.000)")

def shellsort(nuns):
    n = len(nuns)
    h = n // 2
    while h > 0:
        for i in range(h, n):
            temp = nuns[i]
            k = i
            while k >= h and nuns[k - h] > temp:
                nuns[k] = nuns[k - h]
                k -= h
            nuns[k] = temp
        h = h // 2

def gerar_vetor(tamanho):
    return [randint(1, tamanho) for _ in range(tamanho)]

def executar(tamanho, nome):
    print(f"Vetor {nome} ({tamanho} elementos)")
    tracemalloc.start()
    nuns = gerar_vetor(tamanho)
    inicio = time.time()
    tempo_cpu_inicio = time.process_time()

    shellsort(nuns)

    tempo_cpu_fim = time.process_time()
    fim = time.time()
    atual, pico = tracemalloc.get_traced_memory()
    tracemalloc.stop()

    
    print(f"Tempo de execucao : {fim - inicio:.4f} segundos")
    print(f"Tempo de CPU      : {tempo_cpu_fim - tempo_cpu_inicio:.4f} segundos")
    print(f"Memoria usada     : {pico / 1024 / 1024:.2f} MB")
    

menu()  
opcao = int(input("Escolha uma opcao: "))

if opcao == 1:
    executar(10000, "Pequena")
elif opcao == 2:
    executar(100000, "Media")
elif opcao == 3:
    executar(1000000, "Grande")
else:
    print("Opcao invalida")