# codigo_original.py
import time

def es_primo(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

def encontrar_primos(limit=100000):
    primos = []
    for num in range(1, limit+1):
        if es_primo(num):
            primos.append(num)
    return primos

if __name__ == "__main__":
    start = time.time()
    primos = encontrar_primos(100000)
    end = time.time()
    print(f"Encontrados {len(primos)} primos. Tiempo: {end - start:.4f} s")