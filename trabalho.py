from math import sqrt
import threading
import multiprocessing
from timeit import default_timer as timer


def eh_primo(x):
    """
    Retorna o próprio número se for primo, None caso contrário.
    """
    if x < 2:
        return None

    if x == 2:
        return x

    if x % 2 == 0:
        return None

    limit = int(sqrt(x)) + 1
    for i in range(3, limit, 2):
        if x % i == 0:
            return None

    return x


def worker(numeros, primos):
    """
    Função executada por cada thread
    """
    for num in numeros:
        resultado = eh_primo(num)
        if resultado is not None:
            primos.append(resultado)


def encontrar_primos_no_intervalo(inicio, quantidade, n_workers):
    intervalo = list(range(inicio, inicio + quantidade))

    start_total = timer()

    primos = []
    threads = []

    # Divide o intervalo entre as threads
    chunk_size = len(intervalo) // n_workers

    start_coleta = timer()

    for i in range(n_workers):
        inicio_chunk = i * chunk_size
        fim_chunk = None if i == n_workers - 1 else (i + 1) * chunk_size

        parte = intervalo[inicio_chunk:fim_chunk]

        t = threading.Thread(target=worker, args=(parte, primos))
        threads.append(t)
        t.start()

    # Espera todas terminarem
    for t in threads:
        t.join()

    tempo_coleta = timer() - start_coleta
    tempo_total = timer() - start_total

    return primos, tempo_coleta, tempo_total


def main():
    _inicio = 10**10
    _quantidade = 1000
    _max_workers = multiprocessing.cpu_count()

    print(f"Testando intervalo: {_inicio:,} até {_inicio + _quantidade:,}")
    print(f"Número máximo de workers disponíveis: {_max_workers}\n")

    for n_workers in range(1, _max_workers + 1):
        print(f"\nTestando com {n_workers} thread(s)")

        primos, t_coleta, t_total = encontrar_primos_no_intervalo(
            _inicio, _quantidade, n_workers
        )

        print(f"Primos encontrados: {len(primos)}")

        if primos:
            print(f"  Menor primo: {min(primos):,}")
            print(f"  Maior primo: {max(primos):,}")

        print(f"  Tempo apenas coleta de resultados : {t_coleta:8.4f} s")
        print(f"  Tempo total (execução + coleta): {t_total:8.4f} s")
        print("-" * 30)


if __name__ == "__main__":
    main()