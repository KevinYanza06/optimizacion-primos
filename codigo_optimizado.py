import time
import math
import numpy as np

def es_primo_optimizado(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    
    limite = int(math.sqrt(n)) + 1
    
    for i in range(3, limite, 2):
        if n % i == 0:
            return False
    
    return True

def encontrar_primos_optimizado(limit=100000):
    numeros = np.arange(1, limit+1)
    primos = [int(n) for n in numeros if es_primo_optimizado(int(n))]
    return primos

if __name__ == "__main__":
    inicio = time.time()
    primos = encontrar_primos_optimizado(100000)
    fin = time.time()
    print(f"Encontrados {len(primos)} primos. Tiempo optimizado: {fin - inicio:.4f} s")
